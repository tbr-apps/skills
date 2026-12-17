"""Resume las transacciones de GHL (list-transactions) del período en hora Colombia.

Uso:
    python ventas_periodo.py transacciones.json

Imprime cada pago exitoso con fecha local, monto, contacto y origen, y el total.
Los pagos fallidos y reembolsados se listan aparte para revisarlos.
La clasificación por tipo (venta nueva, upsell, renovación, saldo...) se hace
después, con la nota de cierre y la orden (ver SKILL.md, Paso 1).
"""
import datetime as dt, json, sys

def local(iso):
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00")) - dt.timedelta(hours=5)

def main(path):
    data = json.load(open(path))["data"]["data"]
    ok, otros = [], []
    for t in data:
        fila = (local(t["createdAt"]).strftime("%Y-%m-%d %H:%M"), t["status"], t["amount"],
                t.get("contactName"), t.get("entitySourceName"), t["contactId"])
        (ok if t["status"] == "succeeded" else otros).append(fila)
    for f in sorted(ok):
        print(*f, sep="\t")
    print(f"\nPagos exitosos: {len(ok)} · USD {sum(f[2] for f in ok):,.2f}")
    if otros:
        print("\nRevisar (no suman):")
        for f in sorted(otros):
            print(*f, sep="\t")

if __name__ == "__main__":
    main(sys.argv[1])
