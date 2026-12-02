"""
Automatización: alerta de stock bajo en el picking del CD Nexa-Home (Escobedo, N.L.)
- Lee el inventario del picking (exportado del WMS en CSV).
- Si una ubicación está en o debajo de su mínimo, genera una orden de reabasto desde la reserva
  (lo necesario para llegar al máximo) y un mensaje de alerta para el montacarguista.
- Registra todo en un log y maneja excepciones (datos vacíos o mal capturados) sin detenerse.
"""
import csv, logging
from datetime import datetime

ARCHIVO_INVENTARIO = "inventario_picking.csv"
ARCHIVO_ORDENES = "ordenes_reabasto.csv"
ARCHIVO_LOG = "log_automatizacion.txt"

logging.basicConfig(filename=ARCHIVO_LOG, level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s", encoding="utf-8")
consola = logging.StreamHandler(); consola.setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
logging.getLogger().addHandler(consola)

def revisar_inventario():
    logging.info("Inicio de revisión de stock del picking")
    ordenes, excepciones = [], 0
    with open(ARCHIVO_INVENTARIO, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            try:
                actual = int(fila["stock_actual"])
                minimo = int(fila["stock_minimo"])
                maximo = int(fila["stock_maximo"])
                if not 0 <= actual or not 0 <= minimo < maximo:
                    raise ValueError("Stock o límites inválidos")
                if any(not fila.get(k) for k in ("ubicacion", "sku", "producto", "unidad")):
                    raise ValueError("Campos obligatorios vacíos")
            except (ValueError, KeyError, TypeError):
                excepciones += 1
                logging.warning(f"EXCEPCIÓN en {fila.get('ubicacion')}: dato vacío o inválido -> se manda a revisión manual")
                continue
            if actual <= minimo:
                cantidad = maximo - actual
                ordenes.append({"fecha": datetime.now().strftime("%Y-%m-%d %H:%M"), "ubicacion": fila["ubicacion"],
                                "sku": fila["sku"], "producto": fila["producto"], "reabastecer": cantidad,
                                "unidad": fila["unidad"], "origen": "Reserva (montacargas)"})
                logging.info(f"ALERTA {fila['ubicacion']} {fila['sku']}: quedan {actual} {fila['unidad']} "
                             f"(mínimo {minimo}) -> reabastecer {cantidad}")
            else:
                logging.info(f"OK {fila['ubicacion']} {fila['sku']}: {actual} {fila['unidad']} (mínimo {minimo})")
    with open(ARCHIVO_ORDENES, "w", newline="", encoding="utf-8") as f:
        campos = ["fecha", "ubicacion", "sku", "producto", "reabastecer", "unidad", "origen"]
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(ordenes)
    logging.info(f"Fin: {len(ordenes)} órdenes de reabasto generadas, {excepciones} excepción(es) para revisión manual")
    for o in ordenes:
        print(f"[WhatsApp al montacarguista] Reabastecer {o['reabastecer']} {o['unidad']} de {o['producto']} "
              f"en {o['ubicacion']} desde la reserva.")
    return ordenes, excepciones

if __name__ == "__main__":
    revisar_inventario()
