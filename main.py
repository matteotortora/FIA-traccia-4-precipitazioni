import csv
from analysis import calcola_statistiche
from analysis import stazione_meno_piovosa

def leggi_dati(percorso):
    dati = []

    with open(percorso, "r", encoding="utf-8") as file:
        lettore = csv.DictReader(file)

        for riga in lettore:
            dati.append({
                "date": riga["date"],
                "station": riga["station"],
                "rainfall": float(riga["rainfall"])
            })

    return dati

def filtra_dati(dati, data_inizio, data_fine):
    dati_filtrati = []

    for riga in dati:
        data = riga["date"]

        if data_inizio != "" and data < data_inizio:
            continue

        if data_fine != "" and data > data_fine:
            continue

        dati_filtrati.append(riga)

    return dati_filtrati

def stampa_risultati(statistiche, migliore):
    for riga in statistiche:
        print("Stazione:", riga["station"])

        print(
            "Precipitazioni totali:",
            f"{riga['total_rainfall']:.2f}", "mm"
        )

        print(
            "Percentuale giorni piovosi:",
            f"{riga['rainy_days_pct']:.2f}%"
        )

        print(
            "Media nei giorni piovosi:",
            f"{riga['mean_rainfall_rainy_days']:.2f}", "mm"
        )

        print("----------------------")

    print(
        "Stazione con maggiore percentuale "
        "di giorni senza precipitazioni:",
        migliore
    )

def salva_risultati(percorso, statistiche):
    with open(percorso, "w", newline="",
              encoding="utf-8") as file:

        scrittore = csv.writer(file)

        scrittore.writerow([
            "station",
            "total_rainfall",
            "rainy_days_pct",
            "mean_rainfall_rainy_days"
        ])

        for riga in statistiche:
            scrittore.writerow([
                riga["station"],
                f"{riga['total_rainfall']:.2f}",
                f"{riga['rainy_days_pct']:.2f}",
                f"{riga['mean_rainfall_rainy_days']:.2f}"
            ])

def main():
    percorso = input("Percorso file di input: ")

    dati = leggi_dati(percorso)

    data_inizio = input(
        "Data iniziale (YYYY-MM-DD, oppure Invio): "
    )

    data_fine = input(
        "Data finale (YYYY-MM-DD, oppure Invio): "
    )

    dati_filtrati = filtra_dati(
        dati, data_inizio, data_fine
    )

    if len(dati_filtrati) == 0:
        print("Nessuna misurazione nel periodo selezionato.")
        return

    statistiche = calcola_statistiche(dati_filtrati)

    migliore = stazione_meno_piovosa(statistiche)

    stampa_risultati(statistiche, migliore)

    percorso_output = input("Percorso file di output: ")

    salva_risultati(percorso_output, statistiche)

    print("Risultati salvati correttamente.")


if __name__ == "__main__":
    main()
