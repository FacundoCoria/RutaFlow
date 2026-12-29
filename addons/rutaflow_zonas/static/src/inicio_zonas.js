/** @odoo-module **/
import { patch } from "@web/core/utils/patch";
import { RutaflowInicio } from "@rutaflow_productos/inicio";

patch(RutaflowInicio.prototype, {
    setup() {
        super.setup();
        const poner = (nombre, botones) => {
            this.modulos.find((m) => m.nombre === nombre).botones = botones;
        };
        poner("Zonas de reparto", [["Rutas y mapa", "rutaflow_zonas.ruta_action"]]);
    },
});
