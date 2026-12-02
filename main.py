"""Interfaccia utente per l'analisi delle precipitazioni (studente A).

Legge il CSV, applica l'eventuale selezione per date, richiama le funzioni
di analysis.py, stampa i risultati e li salva in un file CSV.
"""

import csv

try:
    from analysis import compute_station_stats, driest_station
except ImportError:
    # Stub provvisori finché analysis.py (branch computation) non è integrato.
    # Restituiscono valori fissi nel formato concordato nel README.
    def compute_station_stats(records):
        return [
            {"station": "S01", "total_rainfall": 6.0,
             "rainy_days_pct": 40.0, "mean_rainfall_rainy_days": 3.0},
            {"station": "S02", "total_rainfall": 12.0,
             "rainy_days_pct": 60.0, "mean_rainfall_rainy_days": 4.0},
        ]

    def driest_station(stats):
        return "S01"


OUTPUT_FIELDS = ["station", "total_rainfall", "rainy_days_pct",
                 "mean_rainfall_rainy_days"]


def read_data(path):
    """Legge il CSV e restituisce una lista di dizionari con i tipi convertiti."""
    records = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            records.append({
                "date": row["date"],
                "station": row["station"],
                "temperature": float(row["temperature"]),
                "humidity": int(row["humidity"]),
                "pm10": int(row["pm10"]),
                "rainfall": float(row["rainfall"]),
            })
    return records


def filter_by_date(records, start=None, end=None):
    """Mantiene le misurazioni con start <= date <= end (estremi inclusi).

    Un estremo None non viene applicato. Le date YYYY-MM-DD si possono
    confrontare direttamente come stringhe.
    """
    selected = []
    for r in records:
        if start is not None and r["date"] < start:
            continue
        if end is not None and r["date"] > end:
            continue
        selected.append(r)
    return selected


def ask_date(prompt):
    """Chiede una data; restituisce None se l'utente preme solo Invio."""
    value = input(prompt).strip()
    return value if value else None


def print_results(stats, driest):
    """Stampa a terminale le statistiche per stazione e il risultato globale."""
    print()
    print(f"{'Stazione':<10}{'Totale (mm)':>14}{'Giorni piovosi %':>19}"
          f"{'Media giorni piovosi (mm)':>28}")
    for s in stats:
        print(f"{s['station']:<10}{s['total_rainfall']:>14.2f}"
              f"{s['rainy_days_pct']:>19.2f}"
              f"{s['mean_rainfall_rainy_days']:>28.2f}")
    print()
    print(f"Stazione con maggiore percentuale di giorni senza precipitazioni: {driest}")


def write_results(path, stats):
    """Salva le statistiche per stazione in CSV, con intestazione e due decimali."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(OUTPUT_FIELDS)
        for s in stats:
            writer.writerow([
                s["station"],
                f"{s['total_rainfall']:.2f}",
                f"{s['rainy_days_pct']:.2f}",
                f"{s['mean_rainfall_rainy_days']:.2f}",
            ])


def main():
    input_path = input("Percorso del file di input: ").strip()
    records = read_data(input_path)

    start = ask_date("Data iniziale (YYYY-MM-DD, Invio per nessun limite): ")
    end = ask_date("Data finale (YYYY-MM-DD, Invio per nessun limite): ")
    selected = filter_by_date(records, start, end)

    if not selected:
        print("Nessuna misurazione nell'intervallo selezionato.")
        return

    stats = compute_station_stats(selected)
    driest = driest_station(stats)
    print_results(stats, driest)

    output_path = input("Percorso del file di output: ").strip()
    write_results(output_path, stats)
    print(f"Statistiche salvate in {output_path}")


if __name__ == "__main__":
    main()
