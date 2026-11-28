import sys, time, json, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sammler import db, wissen
from sammler.bewertung import bewerten
from sammler.quellen import rss, termine, markt

RSS = b"""<?xml version="1.0"?><rss><channel>
<item><title>Exchange hacked, withdrawals paused</title><link>http://x/1</link>
<pubDate>Sat, 28 Nov 2026 10:00:00 GMT</pubDate><description>drained</description></item>
<item><title>Bitcoin rallies after ETF approval</title><link>http://x/2</link></item>
</channel></rss>"""


def test_bewertung():
    r, richtung, _ = bewerten("Exchange hacked, withdrawals paused")
    assert r == 5 and richtung == "negativ"
    r, richtung, _ = bewerten("Bitcoin rallies after ETF approved")
    assert r == 5 and richtung == "positiv"
    assert bewerten("Wetter heute")[0] == 1


def test_rss_und_duplikate():
    con = db.verbinden(":memory:")
    assert rss.sammeln(con, {"coindesk": "u"}, lader=lambda u: RSS) == 2
    assert rss.sammeln(con, {"coindesk": "u"}, lader=lambda u: RSS) == 0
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
    markt.kraken_preise(con, lader=lambda u: {"result": {"XXBTZEUR": {"c": ["90000.0", "1"]}}})
    assert wissen.letzter_wert(con, "btc_eur") == 90000.0


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("ok", n)
