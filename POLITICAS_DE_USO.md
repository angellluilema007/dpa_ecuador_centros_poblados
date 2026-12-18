# Políticas de Uso, Atribución y Descargo de Responsabilidad (`dpa_ecuador_centros_poblados`)

> **Última actualización:** Diciembre 2026  
> **Versión del paquete:** `1.0.0`

---

## 1. Objeto y alcance
El repositorio **`dpa_ecuador_centros_poblados`** provee una librería geoespacial estandarizada con los **59,901 Centros Poblados / Comunidades del Ecuador** (`loc_p`, `EPSG:4326`) provenientes del Marco Geoestadístico Nacional INEC 2026 (`MGN26`), homologados a códigos DPA (Provincia, Cantón y Parroquia), para consumo en **QGIS** y **aplicaciones de escritorio / Python**.

---

## 2. Licenciamiento y atribución obligatoria
- **Código fuente (`dpa_ecuador_centros_poblados/`, scripts QGIS, documentación):** **Licencia MIT** ([`LICENSE`](./LICENSE)).
- **Puntos de centros poblados (`loc_p`) y códigos DPA:** **INEC** (Instituto Nacional de Estadística y Censos del Ecuador — Marco Geoestadístico Nacional `MGN26` y División Político-Administrativa `DPA`).
- **Enlace territorial parroquial:** Referenciado sobre límites actualizados (`© Colaboradores de OpenStreetMap (ODbL)` + `INEC`).

---

## 3. Descargo de responsabilidad técnica y legal
1. **Carácter referencial:** Las coordenadas y clasificaciones son de uso técnico y referencial para análisis territorial, accesibilidad y modelación de transporte. **No sustituyen** certificaciones oficiales del **INEC**, **CONALI** o **IGM**.
2. **Sin garantía implícita:** Se entrega *"tal cual"* (*"as is"*), conforme a la Licencia MIT.

---

## 4. Buenas prácticas de consumo y privacidad
- En aplicaciones de escritorio utilice siempre la **caché local automática** y valide integridad con `manifest.json` (`SHA-256`).
- En QGIS utilice el formato `.fgb` en *streaming* HTTP o el selector `cargar_centros_poblados_qgis.py`.
- El paquete contiene exclusivamente **ubicaciones de localidades y códigos territoriales públicos**; no incluye datos personales sujetos a la LOPDP.
