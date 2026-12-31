"""Medior rangemelő mérés – 2. modulzáró laborfeladat. Minden zöld teszt 2 pont (F5-öt a tanár értékeli)."""
import base64
import json
import re
import zlib
from pathlib import Path

import pytest

ITT = Path(__file__).resolve().parent


def valtozatok():
    k = (ITT / "valtozatok.txt").read_text().replace("\n", "")
    return json.loads(zlib.decompress(base64.b64decode(k)).decode())


def eredmeny(fuggveny, keresek, csomag):
    try:
        return fuggveny(keresek, csomag)
    except ValueError:
        return "ValueError"


def kvota_valtozat(kod):
    ns = {}
    exec(kod, ns)
    return ns["kvota"]


def test_F1_hatarertekek():
    from f1_hatarertekek import HATARESETEK
    assert len(HATARESETEK) >= 10, f"Legalább 10 eset kell, most {len(HATARESETEK)} van."
    v = valtozatok()
    ref = kvota_valtozat(v["referencia"])
    rossz = [e for e in HATARESETEK if eredmeny(ref, e[0], e[1]) != e[2]]
    assert not rossz, f"Ezek az esetek nem felelnek meg a specifikációnak: {rossz}"
    tulelok = [f"{n}: {m['tipp']}" for n, m in v["mutansok"].items()
               if all(eredmeny(kvota_valtozat(m["kod"]), e[0], e[1]) == e[2] for e in HATARESETEK)]
    lebukott = len(v["mutansok"]) - len(tulelok)
    assert lebukott >= 5, f"Csak {lebukott}/6 hibás változat bukott le. Túlélők: {tulelok}"


def test_F2_szintetikus():
    from f2_szintetikus import general_felhasznalok
    adat = general_felhasznalok(200, seed=42)
    assert isinstance(adat, list) and len(adat) == 200
    kulcsok = {"azonosito", "nev", "email", "kor", "csomag", "keresek_percenkent"}
    assert all(set(f) == kulcsok for f in adat), f"A kulcsok pontosan ezek legyenek: {sorted(kulcsok)}"
    assert sorted(f["azonosito"] for f in adat) == list(range(1, 201)), "Azonosítók: 1..n, egyediek."
    emailek = [f["email"] for f in adat]
    assert len(set(emailek)) == 200, "Az e-mail címek legyenek egyediek."
    assert all(re.fullmatch(r"[a-z0-9._]+@[a-z0-9.-]+\.[a-z]{2,}", e) for e in emailek), "Érvénytelen e-mail cím."
    assert all(isinstance(f["kor"], int) and 14 <= f["kor"] <= 99 for f in adat), "A kor 14 és 99 közötti egész."
    korlat = {"alap": 60, "pro": 600}
    assert all(f["csomag"] in korlat for f in adat)
    assert all(isinstance(f["keresek_percenkent"], int) and 0 <= f["keresek_percenkent"] <= korlat[f["csomag"]] * 1.5 for f in adat)
    assert {14, 99} <= {f["kor"] for f in adat}, "Legyen benne kor 14 és kor 99 is."
    alap = {f["keresek_percenkent"] for f in adat if f["csomag"] == "alap"}
    assert {48, 49, 60, 61} <= alap, "Az alap csomagban legyen 48, 49, 60 és 61 kérés/perc is."
    assert general_felhasznalok(200, seed=42) == adat, "Ugyanarra a seed-re ugyanazt kell adnia."
    assert general_felhasznalok(200, seed=7) != adat, "Más seed-re mást kell adnia."


@pytest.fixture(scope="module")
def mert():
    from f3_hibas_modulok import adatok, meres
    return meres(), adatok()


def test_F3_hibas_modulok_predikcioja(mert):
    from sklearn.metrics import accuracy_score, recall_score
    e, (X_train, X_test, y_train, y_test) = mert
    joslat = e["modell"].predict(X_test)
    pont, felid = accuracy_score(y_test, joslat), recall_score(y_test, joslat)
    assert pont >= 0.75 and felid >= 0.75, f"Pontosság {pont:.3f}, felidézés {felid:.3f} – mindkettő legalább 0,75 kell."


def test_F4_hibavadaszat(mert):
    e, _ = mert
    k = e["kockazatos"]
    assert isinstance(k, list) and len(k) == 3, "Pontosan 3 modulnevet adj vissza listában."
    talalat = len(set(k) & {"billing/szamlazo.py", "core/utemezo.py", "search/index.py"})
    assert talalat >= 2, "A kiválasztott modulok nem a legkockázatosabbak – a predict_proba szerint rendezz."
