"""Clasifica mensajes exportados de GHL (export-messages-by-location) por familia de campaña.

Uso:
    python clasificar_mensajes.py "datos/wa_*.json" [--reglas reglas.json] [--canal WhatsApp]

Entrada: uno o varios JSON guardados tal cual desde la herramienta GHL
({"data": {"messages": [...]}}). Se eliminan duplicados por id.
Salida: tabla por día y familia con envíos salientes y % fallidos.

Las reglas son {familia: [frases clave en minúscula]}. Edita REGLAS_BASE o pasa
un JSON con las del mes (plantillas cambian cada campaña).
"""
import argparse, collections, glob, json, re, unicodedata

REGLAS_BASE = {
    "Evento del mes (invitación y recordatorios)": ["masterclass", "operación 2027", "mañana tenemos una cita", "hoy es operación", "faltan 15 minutos", "estamos en vivo con carlos", "regístrate gratis", "workshop gratuito"],
    "Evento estudiantes": ["como estudiant", "darwin"],
    "Promo (lanzamiento y venta relámpago)": ["navidad", "solo por hoy", "venta relampago", "venta relámpago", "conocer el programa avanzado y la oferta", "black friday", "privilegio"],
    "Automatizaciones base (webinar, no contestó, bienvenida)": ["te felicito", "cada vez falta menos", "guárdame", "decidir quedarte", "sigues por aquí", "cuenta regresiva", "ya estoy en la sala", "estamos en directo", "ya estás en la sala", "cuaderno", "te llame hace un mom"],
}

def norm(texto):
    t = (texto or "").replace("\n", " ").lower()
    t = re.sub(r"https?://\S+", "", t)
    return re.sub(r"\*", "", t)

def familia(texto, reglas):
    t = norm(texto)
    for fam, claves in reglas.items():
        if any(k in t for k in claves):
            return fam
    return "Otros"

def cargar(patron):
    vistos, msgs = set(), []
    for f in sorted(glob.glob(patron)):
        for m in json.load(open(f))["data"]["messages"]:
            if m["id"] not in vistos:
                vistos.add(m["id"]); msgs.append(m)
    return msgs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("patron")
    ap.add_argument("--reglas")
    a = ap.parse_args()
    reglas = json.load(open(a.reglas)) if a.reglas else REGLAS_BASE
    msgs = [m for m in cargar(a.patron) if m.get("direction") == "outbound"]
    tabla = collections.defaultdict(collections.Counter)
    for m in msgs:
        fam = "Asesor (manual)" if m.get("source") in ("app", "mobile") else familia(m.get("body"), reglas)
        k = (m["dateAdded"][:10], fam)
        tabla[k]["envios"] += 1
        tabla[k]["fallidos"] += m.get("status") in ("failed", "undelivered")
    print("dia\tfamilia\tenvios\tfallidos_%")
    for (dia, fam), c in sorted(tabla.items()):
        print(f"{dia}\t{fam}\t{c['envios']}\t{round(100*c['fallidos']/c['envios'],1)}")

if __name__ == "__main__":
    main()
