"""Regelbasierte Bewertung von Meldungen (Relevanz 1-5, Richtung).

Bewusst einfach und ohne API-Key. Später kann hier Claude eingehängt werden.
"""
import re

# (Muster, Relevanz) - der höchste Treffer gewinnt
RELEVANZ_REGELN = [
    (r"\b(hack|exploit|drained|stolen|rug ?pull|insolven|bankrupt|withdrawals? (paused|halted|suspended))\b", 5),
    (r"\b(fomc|federal reserve|fed (cuts?|hikes?|holds?)|rate (cut|hike|decision)|interest rate|zinsentscheid)\b", 5),
    (r"\b(sec (approv\w*|reject\w*|sues?|charges)|etf (approv|reject|launch)\w*|ban(s|ned)? crypto)\b", 5),
    (r"\b(cpi|inflation|nonfarm|payrolls?|unemployment|gdp|powell|lagarde|ecb)\b", 4),
    (r"\b(regulat|mica|bafin|esma|lawsuit|settlement|delist|listing|unlock|hard fork|upgrade)\b", 3),
    (r"\b(bitcoin|btc|ethereum|eth|solana|sol|stablecoin|tether|usdc)\b", 2),
]

NEGATIV = r"\b(hack|exploit|crash|plunge|ban|sues?|lawsuit|insolven|bankrupt|delist|drop|falls?|sell-?off|hike|reject)"
POSITIV = r"\b(approv|surge|rall(y|ies)|record|adopt|cuts?|launch|inflows?|all-time high)"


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
