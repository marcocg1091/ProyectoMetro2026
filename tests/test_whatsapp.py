"""Adaptador de WhatsApp con cargas de ejemplo con la forma de las de Meta, sin red."""
import hashlib
import hmac
import json
import tempfile
import unittest
from datetime import datetime

from metronow import config, textos
from metronow.bot import Bot
from metronow.estado import Almacen
from metronow.whatsapp import a_formato_whatsapp, extraer_mensajes, firma_valida, procesar, verificar_suscripcion
from tests.apoyo import feed_real

TS = int(datetime(2026, 12, 15, 7, 10, tzinfo=config.ZONA_LIMA).timestamp())


def carga(tipo="text", cuerpo="¿pasa el SX?"):
    m = {"from": "51987654321", "id": "wamid.X", "timestamp": str(TS), "type": tipo}
    if tipo == "text":
        m["text"] = {"body": cuerpo}
    return {"object": "whatsapp_business_account",
            "entry": [{"id": "1", "changes": [{"field": "messages", "value": {"messaging_product": "whatsapp", "messages": [m]}}]}]}


class TestWhatsApp(unittest.TestCase):
    def test_verificacion(self):
        self.assertEqual(verificar_suscripcion("hub.mode=subscribe&hub.verify_token=t&hub.challenge=123", "t"), "123")
        self.assertIsNone(verificar_suscripcion("hub.mode=subscribe&hub.verify_token=x&hub.challenge=123", "t"))

    def test_firma(self):
        cuerpo = b'{"a":1}'
        firma = "sha256=" + hmac.new(b"secreto", cuerpo, hashlib.sha256).hexdigest()
        self.assertTrue(firma_valida(cuerpo, firma, "secreto"))
        self.assertFalse(firma_valida(cuerpo, firma, "otro"))
        self.assertFalse(firma_valida(cuerpo, None, "secreto"))

    def test_hora_de_lima_desde_el_mensaje(self):
        m = extraer_mensajes(carga())[0]
        self.assertEqual((m["hora"].hour, m["hora"].minute), (7, 10))
        self.assertEqual(m["texto"], "¿pasa el SX?")

    def test_procesar_responde_un_mensaje(self):
        bot = Bot(feed=feed_real(), almacen=Almacen(tempfile.mkdtemp()))
        enviados = []
        self.assertEqual(procesar(carga(), bot, lambda n, t: enviados.append((n, t))), 1)
        self.assertEqual(len(enviados), 1)
        self.assertIn("SX está operando", enviados[0][1])

    def test_no_texto(self):
        bot = Bot(feed=feed_real(), almacen=Almacen(tempfile.mkdtemp()))
        enviados = []
        procesar(carga(tipo="audio"), bot, lambda n, t: enviados.append(t))
        self.assertEqual(enviados, [textos.NO_SE_NO_ENTENDIDO])

    def test_negrita_whatsapp(self):
        self.assertEqual(a_formato_whatsapp("El **SX está operando**"), "El *SX está operando*")


if __name__ == "__main__":
    unittest.main()
