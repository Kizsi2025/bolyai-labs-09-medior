"""F3–F4 – Hibás modulok predikciója és hibavadászat (2 + 2 pont).

A data/modulok.csv a Bolyai Labs 600 kódmodulja: méret (sorok), ciklomatikus bonyolultság,
az utolsó három hónap változásai, a szerzők száma, a tesztlefedettség (%), és hogy volt-e hiba (hibas: 1).

F3: tanítson egy modellt, amely a teszthalmazon legalább 0,75-ös pontosságot ÉS legalább 0,75-ös
    felidézést ér el a hibás modulokra (az a fontos, hogy a hibás modulokat elkapjuk).
F4: a data/uj_modulok.csv tíz új moduljából válaszd ki a modelleddel a 3 legkockázatosabbat
    (a hiba valószínűsége szerint) – ezeket teszteljük először.

A felosztás kötött (ne változtasd): test_size=0.3, random_state=9, stratify=y.
"""
import pandas as pd
from sklearn.model_selection import train_test_split

JELLEMZOK = ["sorok", "ciklomatikus", "valtozasok", "szerzok", "lefedettseg"]


def adatok():
    """A kötött felosztás: X_train, X_test, y_train, y_test."""
    df = pd.read_csv("data/modulok.csv")
    return train_test_split(df[JELLEMZOK], df["hibas"], test_size=0.3, random_state=9, stratify=df["hibas"])


def meres() -> dict:
    """Visszaadja: {"modell": a betanított modell, "kockazatos": [3 modulnév]}."""
    X_train, X_test, y_train, y_test = adatok()
    modell = ...  # TODO F3: modell választása és tanítása
    uj = pd.read_csv("data/uj_modulok.csv")
    kockazatos = ...  # TODO F4: a 3 legnagyobb hibavalószínűségű modul neve (modell.predict_proba)
    return {"modell": modell, "kockazatos": kockazatos}


if __name__ == "__main__":
    from sklearn.metrics import accuracy_score, recall_score
    X_train, X_test, y_train, y_test = adatok()
    e = meres()
    joslat = e["modell"].predict(X_test)
    print("Pontosság:", round(accuracy_score(y_test, joslat), 3),
          "| felidézés (hibás):", round(recall_score(y_test, joslat), 3))
    print("Először tesztelendő:", e["kockazatos"])
