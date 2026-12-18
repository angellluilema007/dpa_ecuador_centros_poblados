"""dpa_ecuador_centros_poblados — Librería estándar de Centros Poblados / Comunidades de Ecuador (59,901).

Flujo principal:
    from dpa_ecuador_centros_poblados import CentrosPobladosGISClient

    gis = CentrosPobladosGISClient(repo="angellluilema007/dpa_ecuador_centros_poblados")
    zona = gis.seleccionar_provincia("Chimborazo")
    cebadas = gis.seleccionar_parroquia("Cebadas", provincia="Chimborazo")
"""

from .client import (
    CentrosPobladosGISClient,
    ZonaCentrosPoblados,
    cargar_centros_poblados,
    obtener_manifest,
    seleccionar_canton,
    seleccionar_parroquia,
    seleccionar_provincia,
)

__version__ = "1.0.0"
__all__ = [
    "CentrosPobladosGISClient",
    "ZonaCentrosPoblados",
    "seleccionar_provincia",
    "seleccionar_canton",
    "seleccionar_parroquia",
    "cargar_centros_poblados",
    "obtener_manifest",
    "__version__",
]
