# Traccia 4 - Analisi delle precipitazioni

Scrivere un programma Python per l'analisi dei dati di monitoraggio ambientale.

Il file di input è un CSV contenente misurazioni giornaliere relative a diverse stazioni di monitoraggio ambientale. I dati sono sintetici.

Ciascuna riga contiene le seguenti informazioni:

| Campo | Descrizione |
|---|---|
| `date` | Data (`YYYY-MM-DD`) |
| `station` | Identificativo della stazione |
| `temperature` | Temperatura (°C), una cifra decimale |
| `humidity` | Umidità relativa (%), intero |
| `pm10` | Concentrazione di PM10 (µg/m³), intero |
| `rainfall` | Precipitazioni giornaliere (mm), una cifra decimale |

Per ogni coppia stazione-data è presente una sola misurazione. Non vi sono dati mancanti. Nella cartella `data` sono disponibili tre file di test, con rispettivamente 15, 300 e 36.500 misurazioni (intestazione esclusa).

## Elaborazioni richieste

Considerare piovoso un giorno in cui le precipitazioni sono strettamente maggiori di zero.

Per ciascuna stazione calcolare:

1. Le precipitazioni complessive nel periodo selezionato.
2. La percentuale di giorni piovosi sul totale dei giorni osservati.
3. La precipitazione media nei soli giorni piovosi. Se non vi sono giorni piovosi, riportare 0.

Individuare inoltre la stazione con la maggiore percentuale di giorni senza precipitazioni.

## Interfaccia utente

Il programma deve:

- Richiedere il percorso del file di input e leggere i dati.
- Consentire di specificare una data iniziale e una data finale (formato `YYYY-MM-DD`). Entrambi gli estremi sono inclusi. Se una data non viene specificata, non applicare il relativo limite; se entrambe sono omesse, analizzare tutti i dati.
- Visualizzare a terminale le statistiche e il risultato globale richiesto dalla traccia.
- Richiedere il percorso del file di output e salvare le statistiche in formato CSV, con intestazione e una riga per stazione. Il risultato globale deve essere visualizzato a terminale e non va inserito nel CSV.

Se non vi sono misurazioni nell'intervallo selezionato, segnalarlo e terminare senza errori, senza scrivere il file di output. Si assumano input validi (compresi i percorsi e le date specificate). In caso di parità tra stazioni, scegliere quella con identificativo alfabeticamente precedente. Riportare i valori decimali con due cifre decimali in output; non arrotondare le statistiche intermedie. I risultati possono essere riportati in qualsiasi ordine.

## Linee guida per lo svolgimento

- Uno studente sviluppa l'interfaccia utente (`main.py`), inclusa la lettura, la selezione dei dati e la scrittura dei risultati. L'altro sviluppa le funzioni di elaborazione (`analysis.py`). Quest'ultimo modulo non deve interagire con l'utente né leggere o scrivere file.
- Prima di iniziare, concordare le funzioni, i parametri, le strutture dati e i valori restituiti. Riportare brevemente l'interfaccia concordata nel README del fork (un solo studente si occupi della modifica).
- Utilizzare esclusivamente Python e la sua libreria standard. Non è consentito utilizzare NumPy, Pandas, Matplotlib o altre librerie esterne.
- Effettuare un fork per coppia, aggiungere il secondo studente come collaboratore e clonare il fork su entrambi i computer. Sviluppare su due branch distinti, `interface` e `computation`, effettuando commit e push progressivi da parte di entrambi.
- Verificare separatamente le due componenti, anche con semplici dati di prova. Integrare i branch in `main`, verificare il programma completo e fare il push di `main`.
- Al termine delle due ore, aprire una pull request dal `main` del fork verso il `main` del repository del docente. Non effettuare il merge della pull request. Non modificare il branch consegnato dopo la scadenza.

È preferibile consegnare un programma eseguibile che implementa solo parte delle funzionalità richieste, piuttosto che un programma completo ma non funzionante.

## Esempio di risultato

Analizzando l’intero file `data/test_small.csv`, il file di output deve contenere le seguenti informazioni (l’ordine delle righe non è vincolante):

```csv
station,total_rainfall,rainy_days_pct,mean_rainfall_rainy_days
S01,6.00,40.00,3.00
S02,12.00,60.00,4.00
S03,0.00,0.00,0.00
```

Risultato globale a terminale: **Stazione con maggiore percentuale di giorni senza precipitazioni: S03**.

## Estensione facoltativa

Individuare per ciascuna stazione la data della precipitazione giornaliera massima (in caso di parità, la prima data in ordine cronologico). Se non ha piovuto, segnalarlo.

## Interfaccia concordata

Lo studente A sviluppa il modulo `main.py` nel branch `interface`, mentre lo studente B sviluppa il modulo `analysis.py` nel branch `computation`.

I dati vengono rappresentati mediante una lista di dizionari contenenti i campi `date`, `station` e `rainfall`. Il campo `rainfall` viene convertito in float.

Le funzioni concordate sono:

- `calcola_statistiche(dati)`: riceve una lista di misurazioni già filtrate per data e restituisce una lista di dizionari contenenti i campi `station`, `total_rainfall`, `rainy_days_pct` e `mean_rainfall_rainy_days`.
- `stazione_meno_piovosa(statistiche)`: riceve la lista delle statistiche e restituisce l'identificativo della stazione con la maggiore percentuale di giorni senza precipitazioni. In caso di parità viene scelta la stazione alfabeticamente precedente. Se la lista è vuota restituisce None.

Il modulo `main.py` gestisce la lettura, la selezione dei dati, la visualizzazione e il salvataggio dei risultati.

Il modulo `analysis.py` gestisce esclusivamente le elaborazioni statistiche, senza interagire con l'utente e senza leggere o scrivere file.

I risultati vengono formattati con due cifre decimali esclusivamente in fase di output.