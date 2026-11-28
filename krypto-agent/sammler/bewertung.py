"""Regelbasierte Bewertung von Meldungen (Relevanz 1-5, Richtung).

Bewusst einfach und ohne API-Key. Ganze Wörter (mit Endungen), damit
"hacked" trifft, "bank" aber nicht als "ban" zählt.
"""
import re

# (Muster, Relevanz) - der höchste Treffer gewinnt
RELEVANZ_REGELN = [
    (r"\b(hack\w*|exploit\w*|drained|stolen|rug ?pull\w*|insolven\w*|bankrupt\w*|withdrawals? (paused|halted|suspended))\b", 5),
    (r"\b(fomc|fed (cuts?|hikes?|holds?|raises?|lowers?)|rate (cut|hike|decision)s?|zinsentscheid\w*)\b", 5),
    (r"\b(sec (approv\w*|reject\w*|sues?|charges)|etf (approv|reject|launch)\w*|bans? crypto|banned crypto)\b", 5),
    (r"\b(cpi|inflation|nonfarm|payrolls?|unemployment|gdp|powell|lagarde|ecb|interest rates?)\b", 4),
    (r"\b(regulat\w*|mica|bafin|esma|lawsuit\w*|settlement|delist\w*|listing|unlock\w*|hard fork|upgrade\w*)\b", 3),
    (r"\b(bitcoin|btc|ethereum|eth|solana|sol|stablecoin\w*|tether|usdc)\b", 2),
]

NEGATIV = (r"\b(hack\w*|exploit\w*|drained|stolen|crash\w*|plung\w*|bans?|banned|sues?|sued|lawsuit\w*|"
           r"insolven\w*|bankrupt\w*|delist\w*|drops?|dropped|falls?|fell|sell-?off|rate hikes?|hikes? rates|"
           r"reject\w*|loss(es)?|paused|halted|suspended)\b")
POSITIV = (r"\b(approv\w*|surg\w*|rall(y|ies|ied)|record highs?|all-time highs?|adopt\w*|"
           r"rate cuts?|cuts? rates|launch\w*|inflows?)\b")


def bewerten(titel, text=""):
    inhalt = f"{titel} {text}".lower()
    relevanz = 1
    for muster, wert in RELEVANZ_REGELN:
        if re.search(muster, inhalt):
            relevanz = max(relevanz, wert)
    neg = bool(re.search(NEGATIV, inhalt))
    pos = bool(re.search(POSITIV, inhalt))
    if neg and not pos:
        richtung = "negativ"
    elif pos and not neg:
        richtung = "positiv"
    else:
        richtung = "unklar"
    # Regelbasiert = nur mittlere Sicherheit; bei unklarer Richtung niedrig
    konfidenz = "niedrig" if richtung == "unklar" else "mittel"
    return relevanz, richtung, konfidenz
