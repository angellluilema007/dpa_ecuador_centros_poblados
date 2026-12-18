"""Cliente estándar para cargar los 59,901 Centros Poblados / Comunidades de Ecuador
(loc_p INEC MGN26) desde GitHub (con caché local automática) o disco local.
"""

from __future__ import annotations

import hashlib
import json
import os
import unicodedata
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import geopandas as gpd
import pandas as pd

DEFAULT_CACHE_DIR = Path.home() / ".cache" / "dpa_ecuador_centros_poblados"
LOCAL_REPO_ROOT = Path(__file__).resolve().parent.parent


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _norm(val: str) -> str:
    s = unicodedata.normalize("NFKD", str(val)).encode("ascii", "ignore").decode("ascii")
    return " ".join(s.upper().strip().split())


@dataclass
class ZonaCentrosPoblados:
    """Contenedor con los centros poblados filtrados de la provincia, cantón o parroquia."""

    nivel: str
    codigo: str
    nombre: str
    centros: gpd.GeoDataFrame

    def resumen(self) -> dict:
        df = self.centros
        return {
            "NIVEL": self.nivel,
            "CODIGO": self.codigo,
            "NOMBRE": self.nombre,
            "TOTAL_CENTROS": int(len(df)),
            "PRINCIPALES": int((df["PRINCIPAL"] == 1).sum()) if "PRINCIPAL" in df.columns else 0,
            "COMUNIDADES": int((df["PRINCIPAL"] == 0).sum()) if "PRINCIPAL" in df.columns else 0,
            "PARROQUIAS": int(df["DPA_PARROQ"].nunique()) if "DPA_PARROQ" in df.columns else 0,
            "CRS": str(df.crs),
        }

    def listar_centros(self, solo_principales: bool = False) -> pd.DataFrame:
        df = self.centros
        if solo_principales and "PRINCIPAL" in df.columns:
            df = df[df["PRINCIPAL"] == 1]
        cols = [
            c for c in [
                "DPA_CANTON", "DPA_DESCAN", "DPA_PARROQ", "DPA_DESPAR",
                "LOC_COD", "NOM_LOC", "PRINCIPAL", "LAT", "LON",
            ] if c in df.columns
        ]
        return df[cols].reset_index(drop=True)

    def guardar_gpkg(self, destino: str | Path) -> Path:
        """Exporta los centros poblados seleccionados a un GeoPackage listo para QGIS."""
        out = Path(destino)
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.exists():
            out.unlink()
        self.centros.to_file(out, layer="centros_poblados", driver="GPKG")
        return out


class CentrosPobladosGISClient:
    """Cliente reutilizable para apps de escritorio y scripts Python.

    Ejemplos:
        gis = CentrosPobladosGISClient(repo="angellluilema007/dpa_ecuador_centros_poblados")
        ch = gis.seleccionar_provincia("Chimborazo")
        cebadas = gis.seleccionar_parroquia("Cebadas", provincia="Chimborazo")
    """

    def __init__(
        self,
        repo: Optional[str] = None,
        branch: str = "main",
        token: Optional[str] = None,
        local_dir: Optional[str | Path] = None,
        cache_dir: Optional[str | Path] = None,
    ) -> None:
        self.repo = repo or os.environ.get("ECUADOR_CENTROS_REPO")
        self.branch = branch
        self.token = token or os.environ.get("ECUADOR_GIS_TOKEN")
        self.cache_dir = Path(cache_dir) if cache_dir else DEFAULT_CACHE_DIR

        if local_dir is not None:
            self.local_dir: Optional[Path] = Path(local_dir)
        elif not self.repo and (LOCAL_REPO_ROOT / "manifest.json").exists():
            self.local_dir = LOCAL_REPO_ROOT
        else:
            self.local_dir = None

    def _raw_url(self, rel_path: str) -> str:
        if not self.repo:
            raise ValueError(
                "Debes indicar `repo='usuario/repositorio'` (o variable ECUADOR_CENTROS_REPO) "
                "o `local_dir` con la copia local del paquete."
            )
        return f"https://raw.githubusercontent.com/{self.repo}/{self.branch}/{rel_path.lstrip('/')}"

    def _download(self, rel_path: str, expected_sha256: Optional[str] = None, force: bool = False) -> Path:
        dest = self.cache_dir / rel_path
        if dest.exists() and not force:
            if not expected_sha256 or _sha256(dest) == expected_sha256:
                return dest

        dest.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(self._raw_url(rel_path))
        if self.token:
            req.add_header("Authorization", f"token {self.token}")
        with urllib.request.urlopen(req, timeout=60) as resp:
            dest.write_bytes(resp.read())

        if expected_sha256 and _sha256(dest) != expected_sha256:
            dest.unlink(missing_ok=True)
            raise ValueError(f"Checksum SHA-256 inválido al descargar {rel_path}")
        return dest

    def manifest(self, force_refresh: bool = False) -> dict:
        if self.local_dir and (self.local_dir / "manifest.json").exists():
            return json.loads((self.local_dir / "manifest.json").read_text(encoding="utf-8"))
        p = self._download("manifest.json", force=force_refresh)
        return json.loads(p.read_text(encoding="utf-8"))

    def layer_path(self, force_refresh: bool = False) -> Path:
        m = self.manifest(force_refresh=force_refresh)
        meta = m["layers"]["centros_poblados"]
        rel = meta["path"]
        if self.local_dir and (self.local_dir / rel).exists():
            return self.local_dir / rel
        return self._download(rel, expected_sha256=meta.get("sha256"), force=force_refresh)

    def centros_poblados(
        self,
        provincia: Optional[str] = None,
        canton: Optional[str] = None,
        parroquia: Optional[str] = None,
        solo_principales: bool = False,
        tipo_parr: Optional[str] = None,
        crs: Optional[int | str] = None,
    ) -> gpd.GeoDataFrame:
        gdf = gpd.read_file(self.layer_path())
        if provincia:
            q = _norm(provincia)
            mask = (gdf["DPA_PROVIN"] == q.zfill(2)) | (gdf["DPA_DESPRO"].map(_norm) == q)
            gdf = gdf[mask].copy()
        if canton:
            q = _norm(canton)
            mask = (gdf["DPA_CANTON"] == q.zfill(4)) | (gdf["DPA_DESCAN"].map(_norm) == q)
            gdf = gdf[mask].copy()
        if parroquia:
            q = _norm(parroquia)
            mask = (gdf["DPA_PARROQ"] == q.zfill(6)) | (gdf["DPA_DESPAR"].map(_norm) == q)
            gdf = gdf[mask].copy()
        if solo_principales and "PRINCIPAL" in gdf.columns:
            gdf = gdf[gdf["PRINCIPAL"] == 1].copy()
        if tipo_parr and "TIPO_PARR" in gdf.columns:
            gdf = gdf[gdf["TIPO_PARR"].map(_norm) == _norm(tipo_parr)].copy()
        if crs:
            gdf = gdf.to_crs(crs)
        return gdf.reset_index(drop=True)

    def seleccionar_provincia(
        self, provincia: str, solo_principales: bool = False, crs: Optional[int | str] = None
    ) -> ZonaCentrosPoblados:
        gdf = self.centros_poblados(provincia=provincia, solo_principales=solo_principales, crs=crs)
        if gdf.empty:
            raise ValueError(f"Provincia no encontrada: '{provincia}'")
        row = gdf.iloc[0]
        return ZonaCentrosPoblados("PROVINCIA", str(row["DPA_PROVIN"]), str(row["DPA_DESPRO"]), gdf)

    def seleccionar_canton(
        self,
        canton: str,
        provincia: Optional[str] = None,
        solo_principales: bool = False,
        crs: Optional[int | str] = None,
    ) -> ZonaCentrosPoblados:
        gdf = self.centros_poblados(provincia=provincia, canton=canton, solo_principales=solo_principales, crs=crs)
        if gdf.empty:
            raise ValueError(f"Cantón no encontrado: '{canton}'")
        row = gdf.iloc[0]
        return ZonaCentrosPoblados("CANTON", str(row["DPA_CANTON"]), str(row["DPA_DESCAN"]), gdf)

    def seleccionar_parroquia(
        self,
        parroquia: str,
        provincia: Optional[str] = None,
        canton: Optional[str] = None,
        solo_principales: bool = False,
        crs: Optional[int | str] = None,
    ) -> ZonaCentrosPoblados:
        gdf = self.centros_poblados(
            provincia=provincia, canton=canton, parroquia=parroquia,
            solo_principales=solo_principales, crs=crs,
        )
        if gdf.empty:
            raise ValueError(f"Parroquia no encontrada: '{parroquia}'")
        row = gdf.iloc[0]
        return ZonaCentrosPoblados("PARROQUIA", str(row["DPA_PARROQ"]), str(row["DPA_DESPAR"]), gdf)


def obtener_manifest(repo: Optional[str] = None, branch: str = "main", local_dir: Optional[str | Path] = None) -> dict:
    return CentrosPobladosGISClient(repo=repo, branch=branch, local_dir=local_dir).manifest()


def cargar_centros_poblados(
    provincia: Optional[str] = None,
    canton: Optional[str] = None,
    parroquia: Optional[str] = None,
    solo_principales: bool = False,
    tipo_parr: Optional[str] = None,
    crs: Optional[int | str] = None,
    repo: Optional[str] = None,
    branch: str = "main",
    local_dir: Optional[str | Path] = None,
) -> gpd.GeoDataFrame:
    return CentrosPobladosGISClient(repo=repo, branch=branch, local_dir=local_dir).centros_poblados(
        provincia=provincia, canton=canton, parroquia=parroquia,
        solo_principales=solo_principales, tipo_parr=tipo_parr, crs=crs,
    )


def seleccionar_provincia(
    provincia: str, solo_principales: bool = False, crs: Optional[int | str] = None,
    repo: Optional[str] = None, branch: str = "main", local_dir: Optional[str | Path] = None,
) -> ZonaCentrosPoblados:
    return CentrosPobladosGISClient(repo=repo, branch=branch, local_dir=local_dir).seleccionar_provincia(
        provincia=provincia, solo_principales=solo_principales, crs=crs
    )


def seleccionar_canton(
    canton: str, provincia: Optional[str] = None, solo_principales: bool = False, crs: Optional[int | str] = None,
    repo: Optional[str] = None, branch: str = "main", local_dir: Optional[str | Path] = None,
) -> ZonaCentrosPoblados:
    return CentrosPobladosGISClient(repo=repo, branch=branch, local_dir=local_dir).seleccionar_canton(
        canton=canton, provincia=provincia, solo_principales=solo_principales, crs=crs
    )


def seleccionar_parroquia(
    parroquia: str, provincia: Optional[str] = None, canton: Optional[str] = None,
    solo_principales: bool = False, crs: Optional[int | str] = None,
    repo: Optional[str] = None, branch: str = "main", local_dir: Optional[str | Path] = None,
) -> ZonaCentrosPoblados:
    return CentrosPobladosGISClient(repo=repo, branch=branch, local_dir=local_dir).seleccionar_parroquia(
        parroquia=parroquia, provincia=provincia, canton=canton,
        solo_principales=solo_principales, crs=crs,
    )
