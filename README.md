# dpa_ecuador_centros_poblados

Libreria publica de Python y datos geoespaciales para consultar los **59,901 centros poblados y comunidades** de Ecuador.

Los datos corresponden a las localidades `loc_p` del Marco Geoestadistico Nacional INEC 2026 (MGN26), homologadas a la Division Político-Administrativa (DPA) de Provincia, Canton y Parroquia.

- Formato: FlatGeobuf
- Sistema de referencia: EPSG:4326 (WGS 84)
- Tamaño: aproximadamente 17.90 MB
- Version del paquete: 1.0.0

## Contenido del repositorio

```text
dpa_ecuador_centros_poblados/
├── data/
│   └── centros_poblados.fgb
├── dpa_ecuador_centros_poblados/
│   ├── __init__.py
│   └── client.py
├── qgis/
│   ├── Ecuador_Centros_Poblados_Online.qlr
│   └── cargar_centros_poblados_qgis.py
├── manifest.json
├── pyproject.toml
├── LICENSE
├── POLITICAS_DE_USO.md
└── README.md
```

## Instalacion

Instala el paquete directamente desde GitHub:

```bash
pip install "git+https://github.com/angellluilema007/dpa_ecuador_centros_poblados.git"
```

Para actualizar una instalacion existente:

```bash
pip install --upgrade --force-reinstall "git+https://github.com/angellluilema007/dpa_ecuador_centros_poblados.git"
```

## Uso desde Python

```python
from dpa_ecuador_centros_poblados import CentrosPobladosGISClient

gis = CentrosPobladosGISClient(
    repo="angellluilema007/dpa_ecuador_centros_poblados"
)

ch = gis.seleccionar_provincia("Chimborazo")
print(ch.resumen())
print(ch.listar_centros())

cebadas = gis.seleccionar_parroquia(
    "Cebadas",
    provincia="Chimborazo",
)
print(cebadas.listar_centros(solo_principales=True))
```

El cliente descarga el archivo desde GitHub, valida su SHA-256 y guarda una copia local en:

```text
~/.cache/dpa_ecuador_centros_poblados/
```

También puede utilizarse sin descarga al instalarse junto a una copia local del repositorio:

```python
gis = CentrosPobladosGISClient(
    local_dir=r"C:\ruta\al\repositorio"
)
```

## Exportar a GeoPackage

```python
cebadas.guardar_gpkg("cebadas_centros_poblados.gpkg")
```

## Uso desde QGIS

Abre la Consola de Python de QGIS con `Ctrl+Alt+P` y ejecuta:

```python
import urllib.request

script_url = (
    "https://raw.githubusercontent.com/"
    "angellluilema007/dpa_ecuador_centros_poblados/"
    "main/qgis/cargar_centros_poblados_qgis.py"
)
exec(urllib.request.urlopen(script_url).read().decode("utf-8"))
```

También puedes cargar el dataset directamente como capa por URL HTTP(S):

```text
https://raw.githubusercontent.com/angellluilema007/dpa_ecuador_centros_poblados/main/data/centros_poblados.fgb
```

## Atributos

| Campo | Descripcion |
|---|---|
| `DPA_PROVIN` | Codigo de provincia |
| `DPA_DESPRO` | Nombre de provincia |
| `DPA_CANTON` | Codigo de canton |
| `DPA_DESCAN` | Nombre de canton |
| `DPA_PARROQ` | Codigo de parroquia |
| `DPA_DESPAR` | Nombre de parroquia |
| `TIPO_PARR` | Tipo de parroquia: `URBANA` o `RURAL` |
| `REGION` | Region geografica |
| `LOC_COD` | Codigo de la localidad |
| `NOM_LOC` | Nombre de la localidad |
| `PRINCIPAL` | `1` para centro principal y `0` para comunidad |
| `FCODE` | Codigo de clasificacion |
| `ANIO` | Año del dato |
| `FUENTE` | Fuente del dato |
| `LAT` | Latitud |
| `LON` | Longitud |

## Integridad

El manifiesto [manifest.json](./manifest.json) contiene el tamaño, el número de entidades y el SHA-256 del archivo de datos. El paquete verifica el checksum antes de utilizar la copia descargada.

## Licencia y atribucion

- Licencia: [MIT](./LICENSE)
- Politicas de uso y atribucion: [POLITICAS_DE_USO.md](./POLITICAS_DE_USO.md)

Repositorio publico:

https://github.com/angellluilema007/dpa_ecuador_centros_poblados
