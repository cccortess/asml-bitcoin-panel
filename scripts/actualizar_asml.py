#!/usr/bin/env python3
"""Actualiza datos.json con el precio de ASML (Nasdaq) desde Yahoo Finance.

Lo ejecuta una GitHub Action a las 08:00 y a las 21:00 (hora de Madrid).
Desde un servidor no hay bloqueo CORS, así que Yahoo sí responde.
"""
import json
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

URL = "https://query1.finance.yahoo.com/v8/finance/chart/ASML?interval=1d&range=5d"


def main() -> None:
    peticion = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=30) as respuesta:
        datos = json.load(respuesta)

    resultado = datos["chart"]["result"][0]
    meta = resultado["meta"]
    cierres = [c for c in resultado["indicators"]["quote"][0]["close"] if c is not None]

    precio = round(meta["regularMarketPrice"], 2)
    # El último cierre diario es el precio actual; el anterior es el cierre previo.
    cierre_anterior = round(cierres[-2], 2) if len(cierres) >= 2 else precio
    momento = datetime.fromtimestamp(meta["regularMarketTime"], ZoneInfo("Europe/Madrid"))

    salida = {
        "precio": precio,
        "cierreAnterior": cierre_anterior,
        "fecha": momento.strftime("%d/%m/%Y %H:%M") + " (hora de Madrid)",
        "actualizado": datetime.now(ZoneInfo("Europe/Madrid")).isoformat(timespec="seconds"),
    }
    with open("datos.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ASML actualizado:", salida)


if __name__ == "__main__":
    main()
