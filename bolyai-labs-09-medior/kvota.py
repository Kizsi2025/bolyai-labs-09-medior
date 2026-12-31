"""Bolyai Labs – kvótaellenőrző az MI-hívásokhoz.

Specifikáció:
- Csomagok és percenkénti korlátok: "alap" 60 kérés, "pro" 600 kérés.
- Ha a percenkénti kérések száma legfeljebb a korlát 80%-a: "ok".
- Ha a 80%-nál több, de legfeljebb a korlát: "lassit".
- Ha a korlátnál több: "tilt".
- Negatív kérésszámra és ismeretlen csomagra ValueError.
"""

KORLATOK = {"alap": 60, "pro": 600}
FIGYELMEZTETESI_ARANY = 0.8


def kvota(keresek: int, csomag: str) -> str:
    """Visszaadja, mi történjen a kérésekkel: "ok", "lassit" vagy "tilt"."""
    if csomag not in KORLATOK:
        raise ValueError(f"Ismeretlen csomag: {csomag}")
    if keresek < 0:
        raise ValueError("A kérések száma nem lehet negatív.")
    korlat = KORLATOK[csomag]
    if keresek <= FIGYELMEZTETESI_ARANY * korlat:
        return "ok"
    if keresek <= korlat:
        return "lassit"
    return "tilt"
