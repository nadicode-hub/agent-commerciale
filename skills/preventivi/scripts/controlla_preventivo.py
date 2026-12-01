#!/usr/bin/env python3
"""Verifica aritmetica di un preventivo (righe, sconti, IVA, totale e margine minimo).

Uso:
  python3 controlla_preventivo.py preventivo.json

Formato JSON atteso:
{
  "margine_minimo_pct": 25.0,
  "righe": [
    {
      "codice": "ART-01",
      "descrizione": "Prodotto",
      "quantita": 2,
      "prezzo_unitario": 100.0,
      "sconto_pct": 10.0,
      "aliquota_iva_pct": 22.0,
      "costo_unitario": 60.0
    }
  ]
}
"""
from __future__ import annotations

import json
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

Q2 = Decimal("0.01")
HUNDRED = Decimal("100")


def d(value: object) -> Decimal:
    return Decimal(str(value))


def r2(value: Decimal) -> Decimal:
    return value.quantize(Q2, rounding=ROUND_HALF_UP)


def fmt_it(value: Decimal) -> str:
    s = f"{r2(value):,.2f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def check_quote(payload: dict) -> dict:
    righe = payload.get("righe")
    if not isinstance(righe, list) or not righe:
        raise ValueError("Il file deve contenere una lista non vuota 'righe'.")

    min_margin = payload.get("margine_minimo_pct")
    min_margin_d = d(min_margin) if min_margin is not None else None

    imponibile = Decimal("0")
    iva_per_aliquota: dict[str, Decimal] = {}
    costo_totale = Decimal("0")
    ha_costi = False
    anomalie: list[str] = []
    dettaglio: list[dict] = []

    for idx, riga in enumerate(righe, start=1):
        qty = d(riga["quantita"])
        price = d(riga["prezzo_unitario"])
        disc = d(riga.get("sconto_pct", 0))
        vat = d(riga.get("aliquota_iva_pct", 22))
        if qty <= 0:
            anomalie.append(f"Riga {idx}: quantità non positiva ({qty}).")
        if price < 0:
            anomalie.append(f"Riga {idx}: prezzo unitario negativo ({price}).")
        if disc < 0 or disc > HUNDRED:
            anomalie.append(f"Riga {idx}: sconto fuori intervallo ({disc}%).")

        lordo = qty * price
        netto = r2(lordo * (HUNDRED - disc) / HUNDRED)
        iva_riga = r2(netto * vat / HUNDRED)
        imponibile += netto
        vat_key = str(r2(vat))
        iva_per_aliquota[vat_key] = iva_per_aliquota.get(vat_key, Decimal("0")) + iva_riga

        item = {
            "riga": idx,
            "codice": riga.get("codice", ""),
            "descrizione": riga.get("descrizione", ""),
            "netto": float(netto),
            "netto_it": f"{fmt_it(netto)} €",
            "aliquota_iva_pct": float(vat),
        }

        if riga.get("costo_unitario") is not None:
            ha_costi = True
            cost = r2(qty * d(riga["costo_unitario"]))
            costo_totale += cost
            if netto > 0:
                margin_pct = r2((netto - cost) * HUNDRED / netto)
                item["margine_pct"] = float(margin_pct)
                if min_margin_d is not None and margin_pct < min_margin_d:
                    anomalie.append(
                        f"Riga {idx} ({item['codice'] or item['descrizione']}): margine {margin_pct}% sotto la soglia minima {min_margin_d}%."
                    )

        dettaglio.append(item)

    iva_totale = sum(
        (r2(sum(d(x["netto"]) for x in dettaglio if str(r2(d(x["aliquota_iva_pct"]))) == k) * d(k) / HUNDRED) for k in iva_per_aliquota),
        Decimal("0"),
    )
    totale = r2(imponibile + iva_totale)

    risultato: dict = {
        "righe": dettaglio,
        "imponibile": float(r2(imponibile)),
        "imponibile_it": f"{fmt_it(imponibile)} €",
        "iva_totale": float(r2(iva_totale)),
        "iva_totale_it": f"{fmt_it(iva_totale)} €",
        "totale": float(totale),
        "totale_it": f"{fmt_it(totale)} €",
        "anomalie": anomalie,
        "ok": len(anomalie) == 0,
    }
    if ha_costi and imponibile > 0:
        margine_globale = r2((imponibile - costo_totale) * HUNDRED / imponibile)
        risultato["margine_globale_pct"] = float(margine_globale)
        if min_margin_d is not None and margine_globale < min_margin_d:
            risultato["anomalie"].append(
                f"Margine complessivo {margine_globale}% sotto la soglia minima {min_margin_d}%: serve approvazione del titolare."
            )
            risultato["ok"] = False
    return risultato


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: python3 controlla_preventivo.py preventivo.json", file=sys.stderr)
        return 2
    payload = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = check_quote(payload)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
