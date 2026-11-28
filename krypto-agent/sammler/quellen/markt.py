"""Marktdaten und Stimmung: Fear&Greed, CoinGecko-Global, Kraken-Preise, Kraken-Status."""
from .. import db
from ..http import json_holen

FNG = "https://api.alternative.me/fng/?limit=1"
GECKO_GLOBAL = "https://api.coingecko.com/api/v3/global"
KRAKEN_TICKER = "https://api.kraken.com/0/public/Ticker?pair=XBTUSDC,ETHUSDC,SOLUSDC,USDCEUR"
KRAKEN_STATUS = "https://status.kraken.com/api/v2/summary.json"

# Der Käufer handelt nur gegen USDC. usdc_eur ist nur zur Info (Umrechnung in Euro).
KRAKEN_NAMEN = {"XBTUSDC": "btc_usdc", "ETHUSDC": "eth_usdc", "SOLUSDC": "sol_usdc", "USDCEUR": "usdc_eur"}


def fear_greed(con, lader=json_holen):
    d = lader(FNG)["data"][0]
    wert = float(d["value"])
    db.messwert_speichern(con, "fear_greed", wert, "alternative.me")
    # Extremwerte als Ereignis festhalten
    if wert <= 20 or wert >= 80:
        stimmung = d.get("value_classification", "")
        db.ereignis_speichern(
            con, schluessel=f"fng:{d['timestamp']}", quelle="alternative.me",
            kategorie="makro", titel=f"Fear & Greed Index extrem: {int(wert)} ({stimmung})",
            relevanz=3, konfidenz="mittel",
            richtung="negativ" if wert <= 20 else "unklar")
    return 1


def coingecko(con, lader=json_holen):
    d = lader(GECKO_GLOBAL)["data"]
    db.messwert_speichern(con, "btc_dominanz", d["market_cap_percentage"]["btc"], "coingecko")
    db.messwert_speichern(con, "marktkap_aenderung_24h_pct",
                          d["market_cap_change_percentage_24h_usd"], "coingecko")
    return 2


def kraken_preise(con, lader=json_holen):
    erg = lader(KRAKEN_TICKER).get("result", {})
    n = 0
    for pair, daten in erg.items():
        name = KRAKEN_NAMEN.get(pair, pair.lower())
        db.messwert_speichern(con, name, float(daten["c"][0]), "kraken")
        n += 1
    return n


def kraken_status(con, lader=json_holen):
    d = lader(KRAKEN_STATUS)
    indikator = d.get("status", {}).get("indicator", "none")  # none|minor|major|critical
    db.messwert_speichern(con, "kraken_stoerung", 0 if indikator == "none" else 1, "kraken-status")
    n = 0
    for inc in d.get("incidents", []):
        if db.ereignis_speichern(
            con, schluessel=f"kraken-incident:{inc['id']}:{inc.get('status','')}",
            quelle="kraken-status", kategorie="status",
            titel=f"Kraken-Störung: {inc.get('name','')}",
            text=inc.get("status", ""), url=inc.get("shortlink", ""),
            relevanz=4, richtung="negativ", konfidenz="hoch"):
            n += 1
    return n


QUELLEN = {
    "fear_greed": fear_greed,
    "coingecko": coingecko,
    "kraken_preise": kraken_preise,
    "kraken_status": kraken_status,
}


def sammeln(con):
    gesamt = 0
    for name, fn in QUELLEN.items():
        try:
            gesamt += fn(con)
        except Exception as e:
            print(f"[markt] {name}: {e}")
    return gesamt
