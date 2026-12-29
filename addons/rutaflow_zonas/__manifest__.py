{
    "name": "Rutaflow - Zonas de reparto",
    "version": "19.0.1.2.0",
    "depends": ["rutaflow_productos"],
    "data": ["security/ir.model.access.csv", "security/reglas.xml", "views/zonas.xml"],
    "assets": {"web.assets_backend": ["rutaflow_zonas/static/src/inicio_zonas.js",
                                      "rutaflow_zonas/static/src/mapa.js",
                                      "rutaflow_zonas/static/src/mapa.xml"]},
    "license": "LGPL-3",
}
