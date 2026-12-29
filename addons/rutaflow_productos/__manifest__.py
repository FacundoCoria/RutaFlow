{
    "name": "Rutaflow - Productos simples",
    "version": "19.0.1.3.0",
    "depends": ["stock", "sale_management", "point_of_sale", "rutaflow_contactos"],
    "data": ["data/secuencia.xml", "views/productos.xml"],
    "assets": {
        "web.assets_backend": [
            "rutaflow_productos/static/src/inicio.js",
            "rutaflow_productos/static/src/inicio.xml",
        ],
    },
    "application": True,
    "license": "LGPL-3",
}
