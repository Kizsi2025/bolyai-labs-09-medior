# Bolyai Labs – 9. blokk: Medior rangemelő mérés (2. modulzáró laborfeladat)

**Egyéni munka, 40 perc.** 10 pont, a Medior ranghoz legalább 6 kell.

| Feladat | Fájl | Pont | Ki értékeli |
| --- | --- | --- | --- |
| F1 Határérték-elemzés a kvótaellenőrzőhöz | `f1_hatarertekek.py` | 2 | CI: `test_F1_hatarertekek` |
| F2 Szintetikus tesztadat-generátor | `f2_szintetikus.py` | 2 | CI: `test_F2_szintetikus` |
| F3 Hibás modulok predikciója | `f3_hibas_modulok.py` | 2 | CI: `test_F3_hibas_modulok_predikcioja` |
| F4 Hibavadászat: a 3 legkockázatosabb új modul | `f3_hibas_modulok.py` | 2 | CI: `test_F4_hibavadaszat` |
| F5 Szöveges értékelés | `F5_ERTEKELES.md` | 2 | tanár |

A részletes feladatleírás minden fájl elején, a docstringben van.

## Indulás

```bash
git clone https://github.com/<felhasznalonev>/medior-13b-07.git
cd medior-13b-07
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest ellenor        # az elején minden piros
```

Közben: `python f3_hibas_modulok.py` kiírja a modelled eredményeit.

## Beadás

```bash
git add .
git commit -m "meres: Medior rangemelő mérés"
git push
```

Az Actions fülön a **Medior mérés** futás tesztlistájában minden zöld teszt 2 pont. A repó linkjét add be a Teams-feladatba.
