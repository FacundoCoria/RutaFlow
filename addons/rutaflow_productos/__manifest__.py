{
    "name": "Rutaflow - Productos simples",
    "version": "19.0.1.4.0",
    "depends": ["stock", "sale_management", "rutaflow_contactos"],
    "data": ["security/roles.xml", "data/secuencia.xml", "views/productos.xml"],
    "assets": {
        "web.assets_backend": [
            "rutaflow_productos/static/src/inicio.js",
            "rutaflow_productos/static/src/inicio.xml",
        ],
    },
    "application": True,
    "license": "LGPL-3",
}
