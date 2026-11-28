"""Startet den Sammler. Beispiele:
    python -m sammler.run            # Endlosschleife, alle 15 Minuten
    python -m sammler.run --einmal   # ein Durchlauf
"""
import argparse
import time

from . import db
from .quellen import markt, rss, termine


def durchlauf(con):
    n_t = termine.sammeln(con)
    n_r = rss.sammeln(con)
    n_m = markt.sammeln(con)
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] neu: Termine {n_t}, News {n_r}, Messwerte {n_m}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--einmal", action="store_true")
    p.add_argument("--minuten", type=int, default=15)
    a = p.parse_args()
    con = db.verbinden()
    while True:
        durchlauf(con)
        if a.einmal:
            break
        time.sleep(a.minuten * 60)


if __name__ == "__main__":
    main()
