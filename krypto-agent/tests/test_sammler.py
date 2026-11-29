import sys, time, json, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sammler import db, wissen
from sammler.bewertung import bewerten
from sammler.quellen import rss, termine, markt

RSS = b"""<?xml version="1.0"?><rss><channel>
<item><title>Exchange hacked, withdrawals paused</title><link>http://x/1</link>
<pubDate>%s</pubDate><description>drained</description></item>
<item><title>Bitcoin rallies after ETF approval</title><link>http://x/2</link></item>
</channel></rss>""" % time.strftime("%a, %d %b %Y %H:%M:%S GMT", time.gmtime(time.time() - 3600)).encode()


def test_bewertung():
    r, richtung, _ = bewerten("Exchange hacked, withdrawals paused")
    assert r == 5 and richtung == "negativ"
    r, richtung, _ = bewerten("Bitcoin rallies after ETF approved")
    assert r == 5 and richtung == "positiv"
    assert bewerten("Wetter heute")[0] == 1
    assert bewerten("Exchange hacked for $100M")[:2] == (5, "negativ")
    assert bewerten("Hackers drain wallet")[0] == 5
    assert bewerten("Bank of America report on banking")[1] == "unklar"      # "bank" ist kein "ban"
    assert bewerten("Dropbox adds feature")[1] == "unklar"
    assert bewerten("Bitcoin posts record losses")[1] == "negativ"
    assert bewerten("Job cuts at Coinbase")[1] != "positiv"
    assert bewerten("Federal Reserve Board announces approval of application")[0] < 5
    assert bewerten("Fed cuts rates by 25 basis points")[:2] == (5, "positiv")


def test_rss_und_duplikate():
    con = db.verbinden(":memory:")
    assert rss.sammeln(con, {"coindesk": "u"}, lader=lambda u: RSS) == 2
    assert rss.sammeln(con, {"coindesk": "u"}, lader=lambda u: RSS) == 0
    assert len(wissen.kuerzlich(con, 6, 5)) == 2
    # Alte Meldung, eben erst eingesammelt: zählt nach Veröffentlichung, also NICHT als neu
    alt = RSS.replace(b"http://x/1", b"http://x/alt").replace(
        RSS[RSS.index(b"<pubDate>"):RSS.index(b"</pubDate>")], b"<pubDate>Mon, 02 Nov 2026 10:00:00 GMT")
    rss.sammeln(con, {"coindesk": "u"}, lader=lambda u: alt)
    assert len(wissen.kuerzlich(con, 6, 5)) == 2


def test_termine_und_risikofenster():
    con = db.verbinden(":memory:")
    morgen = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 20 * 3600))
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "t.json"
        f.write_text(json.dumps({"fed_fomc_entscheidung": [morgen]}))
        assert termine.sammeln(con, f) == 1
        assert termine.sammeln(con, f) == 0
    assert len(wissen.anstehend(con, 48)) <= 1
    sperre, grund = wissen.risikofenster(con, vor_stunden=48)
    assert sperre and "Zinsentscheidung" in grund


def test_markt_und_kraken_stoerung():
    con = db.verbinden(":memory:")
    markt.fear_greed(con, lader=lambda u: {"data": [{"value": "12", "value_classification": "Extreme Fear", "timestamp": "1"}]})
    assert wissen.letzter_wert(con, "fear_greed") == 12
    markt.kraken_status(con, lader=lambda u: {"status": {"indicator": "major"},
        "incidents": [{"id": "a", "name": "Trading degraded", "status": "investigating"}]})
    sperre, grund = wissen.risikofenster(con, vor_stunden=0)
    assert sperre
    # Kleine Verzögerung bei einem fremden Coin ist KEINE Störung für den Käufer
    markt.kraken_status(con, lader=lambda u: {"status": {"indicator": "minor"},
        "components": [{"name": "Digital Currency Funding", "status": "degraded_performance"},
                       {"name": "Kraken API", "status": "operational"}],
        "incidents": [{"id": "b", "name": "XYZ Funding Delays", "status": "identified", "impact": "minor"}]})
    assert wissen.letzter_wert(con, "kraken_stoerung") == 0
    markt.kraken_status(con, lader=lambda u: {"status": {"indicator": "minor"},
        "components": [{"name": "Kraken API", "status": "partial_outage"}], "incidents": []})
    assert wissen.letzter_wert(con, "kraken_stoerung") == 1
    markt.kraken_preise(con, lader=lambda u: {"result": {"XBTUSDC": {"c": ["90000.0", "1"]}}})
    assert wissen.letzter_wert(con, "btc_usdc") == 90000.0
    assert wissen.letzter_wert(con, "btc_usdc", max_alter_s=600, jetzt=time.time() + 3600) is None   # zu alt
    heute = int(time.time()) // 86400 * 86400                    # Tageskerzen: nur abgeschlossene Tage
    kerzen = [[heute - 2 * 86400, 0, 0, 0, "100.0"], [heute - 86400, 0, 0, 0, "105.0"], [heute, 0, 0, 0, "999.0"]]
    markt.tageskerzen(con, lader=lambda u: {"error": [], "result": {"X": kerzen, "last": 1}})
    assert wissen.tagesschluss(con, "btc_usdc", 5) == [(heute - 2 * 86400, 100.0), (heute - 86400, 105.0)]
    con2 = db.verbinden(":memory:")                              # Beobachter stumm -> Sperre
    assert wissen.risikofenster(con2)[0] and "veraltet" in wissen.risikofenster(con2)[1]


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("ok", n)
