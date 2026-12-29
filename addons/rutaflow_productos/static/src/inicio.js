/** @odoo-module **/
import { user } from "@web/core/user";
import { Component, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class RutaflowInicio extends Component {
    static template = "rutaflow_productos.Inicio";
    static props = ["*"];

    setup() {
        this.action = useService("action");
        onWillStart(async () => {
            if (!(await user.hasGroup("rutaflow_productos.group_admin"))) {
                this.modulos = this.modulos.filter((m) => !["Productos", "Ventas"].includes(m.nombre));
            }
        });
        this.modulos = [
            { nombre: "Clientes", icono: "fa-users", texto: "Gestión de clientes", botones: [
                ["Ver clientes", "contacts.action_contacts"],
            ] },
            { nombre: "Productos", icono: "fa-cube", texto: "Catálogo y precios", botones: [
                ["Ver productos", "rutaflow_productos.producto_action"],
            ] },
            { nombre: "Inventario", icono: "fa-archive", texto: "Stock y movimientos", botones: [
                ["Existencias", "rutaflow_productos.existencias_action"],
                ["Entradas", "stock.action_picking_tree_incoming"],
                ["Salidas", "stock.action_picking_tree_outgoing"],
                ["Movimientos", "stock.stock_move_line_action"],
            ] },
            { nombre: "Ventas", icono: "fa-shopping-cart", texto: "Pedidos y ventas", botones: [] },
            { nombre: "Zonas de reparto", icono: "fa-map-marker", texto: "Organización de repartos", botones: [] },
        ];
    }

    abrir(xmlid) {
        this.action.doAction(xmlid);
    }
}

registry.category("actions").add("rutaflow_inicio", RutaflowInicio);
