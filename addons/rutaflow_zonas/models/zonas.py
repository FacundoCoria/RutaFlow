import time

import requests

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


def buscar_punto(texto):
    """Devuelve (lat, lng) según OpenStreetMap, o None si no lo encuentra."""
    time.sleep(1.1)  # el servicio gratuito admite una consulta por segundo
    try:
        res = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": texto + ", Uruguay", "format": "json", "limit": 1},
            headers={"User-Agent": "RutaFlow (proyecto de tesis)"}, timeout=10)
        res.raise_for_status()
        datos = res.json()
    except (requests.RequestException, ValueError):
        raise UserError("No se pudo consultar el mapa. Probá de nuevo en un momento.")
    return (float(datos[0]["lat"]), float(datos[0]["lon"])) if datos else None


class Zona(models.Model):
    _name = "rutaflow.zona"
    _description = "Zona de reparto"

    name = fields.Char("Nombre", required=True)
    active = fields.Boolean(default=True)
    latitud = fields.Float(digits=(10, 6))
    longitud = fields.Float(digits=(10, 6))
    cliente_ids = fields.One2many("res.partner", "zona_id", string="Clientes")

    _name_unico = models.Constraint("unique(name)", "Ya existe una zona con ese nombre.")

    def write(self, vals):
        if "name" in vals:
            vals = dict(vals, latitud=0, longitud=0)
        return super().write(vals)

    def _ubicar(self):
        self.ensure_one()
        if not (self.latitud or self.longitud):
            punto = buscar_punto(self.name)
            if not punto:
                raise UserError("No se encontró la zona %s. Agregale el departamento al nombre." % self.name)
            self.sudo().write({"latitud": punto[0], "longitud": punto[1]})
        return {"nombre": self.name, "lat": self.latitud, "lng": self.longitud}


class Cliente(models.Model):
    _inherit = "res.partner"

    zona_id = fields.Many2one("rutaflow.zona", string="Zona de reparto", index=True)
    orden_reparto = fields.Integer("Orden de visita")
    reparto_lat = fields.Float(digits=(10, 6), copy=False)
    reparto_lng = fields.Float(digits=(10, 6), copy=False)

    def write(self, vals):
        if {"street", "city", "zona_id"} & set(vals):
            vals = dict(vals, reparto_lat=0, reparto_lng=0)
        return super().write(vals)


class Jornada(models.Model):
    _name = "rutaflow.jornada"
    _description = "Ruta del día"
    _order = "dia, repartidor_id"
    _rec_name = "dia"

    dia = fields.Selection(
        [("1", "Lunes"), ("2", "Martes"), ("3", "Miércoles"), ("4", "Jueves"),
         ("5", "Viernes"), ("6", "Sábado"), ("7", "Domingo")],
        string="Día", required=True)
    repartidor_id = fields.Many2one(
        "res.users", string="Repartidor", required=True,
        domain=lambda self: [("all_group_ids", "in", self.env.ref("rutaflow_productos.group_repartidor").ids)])
    zona_ids = fields.Many2many("rutaflow.zona", string="Zonas")

    _dia_repartidor = models.Constraint(
        "unique(dia, repartidor_id)", "Ese repartidor ya tiene una ruta ese día: editala.")

    @api.constrains("dia", "zona_ids")
    def _revisar_zonas(self):
        for ruta in self:
            otras = self.search([("dia", "=", ruta.dia), ("id", "!=", ruta.id)])
            repetidas = ruta.zona_ids & otras.zona_ids
            if repetidas:
                raise ValidationError("Ya asignadas ese día: %s" % ", ".join(repetidas.mapped("name")))

    def action_mapa(self):
        self.ensure_one()
        if not self.zona_ids:
            raise UserError("Marcá al menos una zona.")
        zonas, clientes, faltan, consultas = [], [], [], 0
        for zona in self.zona_ids:
            zonas.append(zona._ubicar())
            for c in zona.cliente_ids.sorted("orden_reparto"):
                if not (c.reparto_lat or c.reparto_lng) and c.street and consultas < 10:
                    consultas += 1
                    punto = buscar_punto("%s, %s" % (c.street, zona.name))
                    if punto:
                        c.sudo().write({"reparto_lat": punto[0], "reparto_lng": punto[1]})
                if c.reparto_lat or c.reparto_lng:
                    clientes.append({"nombre": c.name, "direccion": c.street or "",
                                     "telefono": c.phone or "", "lat": c.reparto_lat, "lng": c.reparto_lng})
                else:
                    faltan.append(c.name)
        return {"type": "ir.actions.client", "tag": "rutaflow_mapa", "name": "Mapa de la ruta",
                "params": {"zonas": zonas, "clientes": clientes, "faltan": faltan}}
