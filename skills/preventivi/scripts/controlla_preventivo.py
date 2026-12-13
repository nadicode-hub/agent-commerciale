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
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ZERO = Decimal("0")
Q2 = Decimal("0.01")
HUNDRED = Decimal("100")


def parse_decimal(value: object, field: str) -> Decimal:
    if isinstance(value, bool) or value is None:
        raise ValueError(f"campo '{field}' non valido ({value!r})")
    if isinstance(value, str):
        raw = value.strip()
        if not raw:
            raise ValueError(f"campo '{field}' vuoto")
    else:
        raw = str(value)
    try:
        num = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError(f"campo '{field}' non numerico ({value!r})") from exc
    if not num.is_finite():
        raise ValueError(f"campo '{field}' non finito ({value!r})")
    return num


def r2(value: Decimal) -> Decimal:
    return value.quantize(Q2, rounding=ROUND_HALF_UP)


def fmt_it(value: Decimal) -> str:
    s = f"{r2(value):,.2f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def check_quote(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("Il file JSON deve contenere un oggetto radice.")

    righe = payload.get("righe")
    if not isinstance(righe, list) or not righe:
        raise ValueError("Il file deve contenere una lista non vuota 'righe'.")

    anomalie: list[str] = []
    min_margin = payload.get("margine_minimo_pct")
    min_margin_d: Decimal | None = None
    if min_margin is not None:
        try:
            min_margin_d = parse_decimal(min_margin, "margine_minimo_pct")
            if min_margin_d < ZERO or min_margin_d >= HUNDRED:
                anomalie.append(
                    f"Soglia 'margine_minimo_pct' fuori intervallo ({min_margin_d}%)."
                )
        except ValueError as exc:
            anomalie.append(f"Parametro preventivo non valido: {exc}.")

    imponibile = ZERO
    imponibile_per_aliquota: dict[Decimal, Decimal] = {}
    imponibile_con_costi = ZERO
    costo_totale = ZERO
    ha_costi = False
    righe_senza_costo: list[int] = []
    dettaglio: list[dict] = []

    for idx, riga in enumerate(righe, start=1):
        if not isinstance(riga, dict):
            anomalie.append(f"Riga {idx}: formato non valido (atteso oggetto JSON).")
            continue

        codice = str(riga.get("codice") or "")
        descrizione = str(riga.get("descrizione") or "")
        label = codice or descrizione or f"riga {idx}"

        if "quantita" not in riga:
            anomalie.append(f"Riga {idx} ({label}): campo obbligatorio 'quantita' mancante.")
            continue
        if "prezzo_unitario" not in riga:
            anomalie.append(f"Riga {idx} ({label}): campo obbligatorio 'prezzo_unitario' mancante.")
            continue

        try:
            qty = parse_decimal(riga["quantita"], "quantita")
            price = parse_decimal(riga["prezzo_unitario"], "prezzo_unitario")
            disc_raw = riga.get("sconto_pct", 0)
            disc = ZERO if disc_raw is None else parse_decimal(disc_raw, "sconto_pct")
            vat_raw = riga.get("aliquota_iva_pct", 22)
            vat = Decimal("22") if vat_raw is None else parse_decimal(vat_raw, "aliquota_iva_pct")
        except ValueError as exc:
            anomalie.append(f"Riga {idx} ({label}): {exc}.")
            continue

        row_invalid = False
        if qty <= ZERO:
            anomalie.append(f"Riga {idx} ({label}): quantità non positiva ({qty}).")
            row_invalid = True
        if price < ZERO:
            anomalie.append(f"Riga {idx} ({label}): prezzo unitario negativo ({price}).")
            row_invalid = True
        if disc < ZERO or disc > HUNDRED:
            anomalie.append(f"Riga {idx} ({label}): sconto fuori intervallo ({disc}%).")
            row_invalid = True
        if vat < ZERO or vat > HUNDRED:
            anomalie.append(f"Riga {idx} ({label}): aliquota IVA fuori intervallo ({vat}%).")
            row_invalid = True

        lordo = qty * price
        netto = r2(lordo * (HUNDRED - disc) / HUNDRED)

        if not row_invalid:
            imponibile += netto
            vat_key = r2(vat)
            imponibile_per_aliquota[vat_key] = imponibile_per_aliquota.get(vat_key, ZERO) + netto

        item: dict = {
            "riga": idx,
            "codice": codice,
            "descrizione": descrizione,
            "netto": float(netto),
            "netto_it": f"{fmt_it(netto)} €",
            "aliquota_iva_pct": float(r2(vat)),
        }

        declared_raw = riga.get("importo_netto_dichiarato")
        if declared_raw is not None:
            try:
                declared = r2(parse_decimal(declared_raw, "importo_netto_dichiarato"))
                if declared != netto:
                    anomalie.append(
                        f"Riga {idx} ({label}): importo netto dichiarato {fmt_it(declared)} € diverso dal calcolato {fmt_it(netto)} €."
                    )
            except ValueError as exc:
                anomalie.append(f"Riga {idx} ({label}): {exc}.")

        cost_raw = riga.get("costo_unitario")
        if cost_raw is not None:
            try:
                unit_cost = parse_decimal(cost_raw, "costo_unitario")
            except ValueError as exc:
                anomalie.append(f"Riga {idx} ({label}): {exc}.")
                righe_senza_costo.append(idx)
            else:
                if unit_cost < ZERO:
                    anomalie.append(f"Riga {idx} ({label}): costo unitario negativo ({unit_cost}).")
                elif not row_invalid:
                    ha_costi = True
                    cost = r2(qty * unit_cost)
                    costo_totale += cost
                    imponibile_con_costi += netto
                    if netto > ZERO:
                        margin_pct = r2((netto - cost) * HUNDRED / netto)
                        item["margine_pct"] = float(margin_pct)
                        if min_margin_d is not None and margin_pct < min_margin_d:
                            anomalie.append(
                                f"Riga {idx} ({label}): margine {margin_pct}% sotto la soglia minima {min_margin_d}%."
                            )
                    elif cost > ZERO:
                        item["margine_pct"] = None
                        anomalie.append(
                            f"Riga {idx} ({label}): ricavo netto 0,00 € a fronte di costo {fmt_it(cost)} € (margine negativo)."
                        )
        elif not row_invalid:
            righe_senza_costo.append(idx)

        dettaglio.append(item)

    riepilogo_iva: list[dict] = []
    iva_totale = ZERO
    for vat_rate in sorted(imponibile_per_aliquota):
        imp_aliquota = r2(imponibile_per_aliquota[vat_rate])
        iva_aliquota = r2(imp_aliquota * vat_rate / HUNDRED)
        iva_totale += iva_aliquota
        riepilogo_iva.append(
            {
                "aliquota_iva_pct": float(vat_rate),
                "imponibile": float(imp_aliquota),
                "imponibile_it": f"{fmt_it(imp_aliquota)} €",
                "iva": float(iva_aliquota),
                "iva_it": f"{fmt_it(iva_aliquota)} €",
            }
        )

    totale = r2(imponibile + iva_totale)

    if ha_costi and righe_senza_costo:
        anomalie.append(
            f"Costo unitario mancante sulle righe {', '.join(str(i) for i in righe_senza_costo)}: impossibile calcolare il margine complessivo completo."
        )
    elif min_margin_d is not None and not ha_costi:
        anomalie.append(
            f"Soglia margine minimo {min_margin_d}% impostata ma nessun 'costo_unitario' valido fornito: impossibile verificare i margini."
        )

    risultato: dict = {
        "righe": dettaglio,
        "riepilogo_iva": riepilogo_iva,
        "imponibile": float(r2(imponibile)),
        "imponibile_it": f"{fmt_it(imponibile)} €",
        "iva_totale": float(r2(iva_totale)),
        "iva_totale_it": f"{fmt_it(iva_totale)} €",
        "totale": float(totale),
        "totale_it": f"{fmt_it(totale)} €",
        "anomalie": anomalie,
        "ok": len(anomalie) == 0,
    }

    if ha_costi:
        if imponibile_con_costi > ZERO:
            margine_globale = r2((imponibile_con_costi - costo_totale) * HUNDRED / imponibile_con_costi)
            risultato["margine_globale_pct"] = float(margine_globale)
            if min_margin_d is not None and margine_globale < min_margin_d:
                risultato["anomalie"].append(
                    f"Margine complessivo {margine_globale}% sotto la soglia minima {min_margin_d}%: serve approvazione del titolare."
                )
                risultato["ok"] = False
        elif costo_totale > ZERO:
            risultato["margine_globale_pct"] = None
            risultato["anomalie"].append(
                f"Ricavo netto complessivo 0,00 € sulle righe con costo ({fmt_it(costo_totale)} €): margine negativo."
            )
            risultato["ok"] = False

    return risultato


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: python3 controlla_preventivo.py preventivo.json", file=sys.stderr)
        return 2
    try:
        raw_text = Path(sys.argv[1]).read_text(encoding="utf-8")
        payload = json.loads(raw_text)
        out = check_quote(payload)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Errore input preventivo: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
