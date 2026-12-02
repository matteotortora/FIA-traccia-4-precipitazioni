from analysis import calcola_statistiche
from analysis import stazione_meno_piovosa

dati = [
    {"station": "S01", "rainfall": 0.0},
    {"station": "S01", "rainfall": 2.0},
    {"station": "S01", "rainfall": 4.0},
    {"station": "S01", "rainfall": 0.0},
    {"station": "S01", "rainfall": 0.0},
    {"station": "S02", "rainfall": 0.0},
    {"station": "S02", "rainfall": 0.0}
]

risultati = calcola_statistiche(dati)

print(risultati)
print(stazione_meno_piovosa(risultati))

assert risultati[0]["total_rainfall"] == 6.0
assert risultati[0]["rainy_days_pct"] == 40.0
assert risultati[0]["mean_rainfall_rainy_days"] == 3.0
assert risultati[1]["mean_rainfall_rainy_days"] == 0
assert stazione_meno_piovosa(risultati) == "S02"

assert calcola_statistiche([]) == []
assert stazione_meno_piovosa([]) is None

print("Test superati") 