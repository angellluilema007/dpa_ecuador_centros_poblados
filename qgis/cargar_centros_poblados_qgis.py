"""Script rápido para Consola de Python de QGIS:
Abre una ventana desplegable para escoger una provincia y carga en línea desde GitHub
sus Centros Poblados separados en 2 capas (Localidades Principales y Comunidades/Recintos)
dentro de un grupo propio, con zoom automático.
"""

from qgis.PyQt.QtWidgets import QInputDialog
from qgis.core import QgsProject, QgsVectorLayer

REPO = "angellluilema007/dpa_ecuador_centros_poblados"
BRANCH = "main"
URL_CENTROS = f"/vsicurl/https://raw.githubusercontent.com/{REPO}/{BRANCH}/data/centros_poblados.fgb"

PROVINCIAS = [
    "01 - AZUAY", "02 - BOLÍVAR", "03 - CAÑAR", "04 - CARCHI",
    "05 - COTOPAXI", "06 - CHIMBORAZO", "07 - EL ORO", "08 - ESMERALDAS",
    "09 - GUAYAS", "10 - IMBABURA", "11 - LOJA", "12 - LOS RÍOS",
    "13 - MANABÍ", "14 - MORONA SANTIAGO", "15 - NAPO", "16 - PASTAZA",
    "17 - PICHINCHA", "18 - TUNGURAHUA", "19 - ZAMORA CHINCHIPE", "20 - GALÁPAGOS",
    "21 - SUCUMBÍOS", "22 - ORELLANA", "23 - SANTO DOMINGO DE LOS TSÁCHILAS", "24 - SANTA ELENA",
]

eleccion, ok = QInputDialog.getItem(
    iface.mainWindow(),
    "Ecuador Centros Poblados GIS",
    "Escoge la provincia cuyos centros poblados vas a trabajar:",
    PROVINCIAS,
    5,  # Chimborazo por defecto
    False,
)

if ok and eleccion:
    cod, nombre = eleccion.split(" - ", 1)
    lyr_princ = QgsVectorLayer(URL_CENTROS, f"{cod}_{nombre}_Localidades_Principales", "ogr")
    lyr_comun = QgsVectorLayer(URL_CENTROS, f"{cod}_{nombre}_Comunidades_Recintos", "ogr")
    lyr_princ.setSubsetString(f"\"DPA_PROVIN\" = '{cod}' AND \"PRINCIPAL\" = 1")
    lyr_comun.setSubsetString(f"\"DPA_PROVIN\" = '{cod}' AND \"PRINCIPAL\" = 0")

    project = QgsProject.instance()
    root = project.layerTreeRoot()
    grupo = root.addGroup(f"Centros Poblados: {cod} - {nombre}")
    project.addMapLayer(lyr_princ, False)
    project.addMapLayer(lyr_comun, False)
    grupo.addLayer(lyr_princ)
    grupo.addLayer(lyr_comun)

    iface.setActiveLayer(lyr_princ)
    iface.zoomToActiveLayer()
