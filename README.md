# `dpa_ecuador_centros_poblados` — Librería Estándar de Centros Poblados y Comunidades de Ecuador (`17.90 MB`)

Paquete independiente y liviano listo para **GitHub** con los **59,901 centros poblados / comunidades (`loc_p`)** del Marco Geoestadístico Nacional **INEC 2026 (`MGN26`)** (`EPSG:4326`), homologados a Provincia, Cantón y Parroquia (urbana y rural).

---

## 1. Estructura del repositorio (`~17.9 MB`)

```text
dpa_ecuador_centros_poblados/
├── data/
│   └── centros_poblados.fgb                 # 17.90 MB (59,901 puntos, EPSG:4326)
├── dpa_ecuador_centros_poblados/            # Librería Python (online + caché offline)
│   ├── __init__.py
│   └── client.py
├── qgis/
│   ├── Ecuador_Centros_Poblados_Online.qlr  # Carga los 59,901 puntos en 1 clic
│   └── cargar_centros_poblados_qgis.py      # Selector por provincia (Principales + Comunidades)
├── manifest.json                            # Catálogo + SHA-256
├── pyproject.toml                           # Instalable vía pip desde GitHub
├── LICENSE                                  # Licencia MIT
├── POLITICAS_DE_USO.md                      # Políticas de uso y atribución
├── .gitignore
└── README.md
```

---

## 2. Atributos incluidos (`16` campos)
`DPA_PROVIN`, `DPA_DESPRO`, `DPA_CANTON`, `DPA_DESCAN`, `DPA_PARROQ`, `DPA_DESPAR`, `TIPO_PARR` (`URBANA`/`RURAL`), `REGION`, `LOC_COD`, `NOM_LOC`, `PRINCIPAL` (`1`/`0`), `FCODE`, `ANIO`, `FUENTE`, `LAT`, `LON`.

---

## 3. Subir a GitHub

```bash
cd "10.- ecuador-dpa-gis/dpa_ecuador_centros_poblados"
git init
git add .
git commit -m "v1.0.0: Librería estándar dpa_ecuador_centros_poblados (59,901 localidades INEC MGN26)"
git branch -M main
git remote add origin https://github.com/angellluilema007/dpa_ecuador_centros_poblados.git
git push -u origin main
```

---

## 4. Usar en tu App de Escritorio (Python)

```bash
pip install "git+https://github.com/angellluilema007/dpa_ecuador_centros_poblados.git"
```

```python
from dpa_ecuador_centros_poblados import CentrosPobladosGISClient

gis = CentrosPobladosGISClient(repo="angellluilema007/dpa_ecuador_centros_poblados")

# Centros poblados de toda una provincia
ch = gis.seleccionar_provincia("Chimborazo")
print(ch.resumen())

# Centros poblados de una parroquia específica (ej. Cebadas)
cebadas = gis.seleccionar_parroquia("Cebadas", provincia="Chimborazo")
print(cebadas.listar_centros().head())
```

---

## 5. Usar en QGIS (en línea)

- **Escoger 1 provincia como grupo (Principales + Comunidades):** en Consola de Python de QGIS (`Ctrl+Alt+P`), pega:
```python
import urllib.request
exec(urllib.request.urlopen("https://raw.githubusercontent.com/angellluilema007/dpa_ecuador_centros_poblados/main/qgis/cargar_centros_poblados_qgis.py").read().decode("utf-8"))
```
- **Por URL directa (`Protocolo: HTTP(S)`):**
  `https://raw.githubusercontent.com/angellluilema007/dpa_ecuador_centros_poblados/main/data/centros_poblados.fgb`

---

## 6. Licencia y Políticas de Uso
- **Licencia:** [MIT License](./LICENSE)
- **Políticas de uso y atribución (INEC / OSM ODbL):** [POLITICAS_DE_USO.md](./POLITICAS_DE_USO.md)
