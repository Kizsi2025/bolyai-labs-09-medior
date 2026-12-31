"""F2 – Szintetikus tesztadat-generátor (2 pont).

Írj függvényt, amely n darab kitalált felhasználót generál a kvótaellenőrző teszteléséhez.
Minden felhasználó egy szótár, pontosan ezekkel a kulcsokkal:
    azonosito (1..n, egyedi egész), nev (szöveg), email (egyedi, kisbetűs, pl. anna.kiss7@pelda.hu),
    kor (14..99 egész), csomag ("alap" vagy "pro"), keresek_percenkent (0 és a csomag korlátjának 1,5-szöröse közötti egész)

További követelmények:
- Ugyanarra a seed-re ugyanazt adja, más seed-re mást (használd: rng = random.Random(seed)).
- Határérték-tudatos: ha n >= 50, legyen benne kor 14 és kor 99, és az "alap" csomagban
  legyen pontosan 48, 49, 60 és 61 kérés/perc is.
- Ne használj valódi személyes adatot.
"""
import random


def general_felhasznalok(n: int, seed: int) -> list[dict]:
    """n darab szintetikus felhasználó a fenti szabályok szerint."""
    rng = random.Random(seed)
    ...  # TODO
