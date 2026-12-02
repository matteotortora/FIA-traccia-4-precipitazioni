def compute_station_stats(records):
    """records: lista di dizionari (già filtrati per data).
    Restituisce una lista di dizionari, uno per stazione, ordinata per stazione:
    {"station": "S01", "total_rainfall": float,
     "rainy_days_pct": float, "mean_rainfall_rainy_days": float}
    (valori non arrotondati)"""
    # Raggruppa le precipitazioni per stazione
    rain_by_station = {}
    for r in records:
        station = r["station"]
        if station not in rain_by_station:
            rain_by_station[station] = []
        rain_by_station[station].append(r["rainfall"])

    stats = []
    for station in sorted(rain_by_station):
        values = rain_by_station[station]
        total = sum(values)
        rainy = [v for v in values if v > 0]
        rainy_pct = len(rainy) / len(values) * 100
        mean_rainy = sum(rainy) / len(rainy) if rainy else 0.0
        stats.append({
            "station": station,
            "total_rainfall": total,
            "rainy_days_pct": rainy_pct,
            "mean_rainfall_rainy_days": mean_rainy,
        })
    return stats

def driest_station(stats):
    """stats: l'output di compute_station_stats.
    Restituisce l'id della stazione con la % più alta di giorni senza pioggia
    (a parità, la prima in ordine alfabetico)."""
    best = None
    for s in sorted(stats, key=lambda s: s["station"]):
        dry_pct = 100 - s["rainy_days_pct"]
        if best is None or dry_pct > best[1]:
            best = (s["station"], dry_pct)
    return best[0] if best else None


if __name__ == "__main__":
    # Piccolo test con dati di prova scritti nel codice
    prova = [
        {"date": "2026-10-01", "station": "S01", "rainfall": 2.0},
        {"date": "2026-10-02", "station": "S01", "rainfall": 0.0},
        {"date": "2026-10-01", "station": "S02", "rainfall": 0.0},
        {"date": "2026-10-02", "station": "S02", "rainfall": 0.0},
    ]
    risultati = compute_station_stats(prova)
    print(risultati)
    # atteso: S01 totale 2.0, 50.0%, media 2.0 ; S02 totale 0.0, 0.0%, media 0.0
    print(driest_station(risultati))  # atteso: S02
