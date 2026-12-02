def raggruppa_stazioni(dati):
    stazioni = {}

    for riga in dati:
        station = riga["station"]
        rainfall = riga["rainfall"]

        if station not in stazioni:
            stazioni[station] = []

        stazioni[station].append(rainfall)

    return stazioni   
  
def calcola_statistiche(dati):
    stazioni = raggruppa_stazioni(dati)
    risultati = []

    for station in stazioni:
        precipitazioni = stazioni[station]

        totale = sum(precipitazioni)
        giorni_totali = len(precipitazioni)

        giorni_piovosi = 0

        for pioggia in precipitazioni:
            if pioggia > 0:
                giorni_piovosi += 1

        percentuale = giorni_piovosi / giorni_totali * 100

        if giorni_piovosi > 0:
            media = totale / giorni_piovosi
        else:
            media = 0

        risultati.append({
            "station": station,
            "total_rainfall": totale,
            "rainy_days_pct": percentuale,
            "mean_rainfall_rainy_days": media
        })

    return risultati 
def stazione_meno_piovosa(statistiche):
    migliore = None
    percentuale_minima = 101

    for riga in statistiche:
        station = riga["station"]
        percentuale = riga["rainy_days_pct"]

        if percentuale < percentuale_minima:
            migliore = station
            percentuale_minima = percentuale

        elif percentuale == percentuale_minima:
            if station < migliore:
                migliore = station

    return migliore 