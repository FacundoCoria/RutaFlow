/** @odoo-module **/
import { Component, onMounted, onWillStart, onWillUnmount, useRef } from "@odoo/owl";
import { loadCSS, loadJS } from "@web/core/assets";
import { registry } from "@web/core/registry";

const LEAFLET = "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/";

export class RutaflowMapa extends Component {
    static template = "rutaflow_zonas.Mapa";
    static props = ["*"];

    setup() {
        this.zonas = this.props.action.params?.zonas || [];
        this.clientes = this.props.action.params?.clientes || [];
        this.faltan = this.props.action.params?.faltan || [];
        this.ref = useRef("mapa");
        const paradas = this.clientes.length ? this.clientes : this.zonas;
        this.url = "https://www.google.com/maps/dir/" +
            paradas.slice(0, 10).map((p) => `${p.lat},${p.lng}`).join("/");
        onWillStart(() => Promise.all([loadJS(LEAFLET + "leaflet.min.js"), loadCSS(LEAFLET + "leaflet.min.css")]));
        onMounted(() => {
            const L = window.L;
            this.mapa = L.map(this.ref.el).setView([-34.9, -56.16], 11);
            L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
                attribution: "© OpenStreetMap",
            }).addTo(this.mapa);
            const texto = (lineas) => {
                const div = document.createElement("div");
                div.style.whiteSpace = "pre-line";
                div.textContent = lineas.filter(Boolean).join("\n");
                return div;
            };
            const puntos = [...this.zonas, ...this.clientes].map((p) => [p.lat, p.lng]);
            this.zonas.forEach((z) => {
                L.circle([z.lat, z.lng], { radius: 800 }).addTo(this.mapa)
                    .bindTooltip(texto([z.nombre]), { permanent: true, direction: "top" });
            });
            this.clientes.forEach((c) => {
                L.circleMarker([c.lat, c.lng], { radius: 8, color: "#d9480f", fillOpacity: 0.9 })
                    .addTo(this.mapa)
                    .bindPopup(texto([c.nombre, c.direccion, c.telefono]));
            });
            if (puntos.length) {
                this.mapa.fitBounds(puntos, { padding: [50, 50], maxZoom: 14 });
            }
        });
        onWillUnmount(() => this.mapa?.remove());
    }
}

registry.category("actions").add("rutaflow_mapa", RutaflowMapa);
