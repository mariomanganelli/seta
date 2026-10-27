# SETA — sito aziendale

Sito statico realizzato con il flusso Sites. La homepage e tutte le pagine navigabili sono nella cartella principale del progetto. Non richiede installazioni per la consultazione: aprire `index.html` in un browser.

## Pagine e funzionalità

- Homepage, catalogo prodotti, lavorazioni, storia, gallery e contatti.
- 34 schede prodotto, con nomi ricavati dai file forniti.
- 125 fotografie, in copie WebP ottimizzate per il sito.
- Filtri per tipologia, ricerca anche senza accenti, stato senza risultati e ripristino filtri.
- Viste prodotto selezionabili e ingrandimento con frecce e tastiera.
- Gallery filtrabile per modello, con caricamento progressivo delle fotografie.
- Impaginazione per computer, tablet e telefono; menu mobile, etichette accessibili e navigazione da tastiera.
- Modulo contatti che prepara un messaggio email. L’utente lo invia dal proprio programma di posta. Non è presente un servizio di invio automatico o un database.

## Fotografie e denominazioni

`Starseduti-pictures` contiene gli originali, che non sono stati modificati. Le copie per il sito si trovano in `assets/images`; la relazione fra ciascuna copia e l’originale è registrata in `content/products.json`.

Sono stati riuniti gli export dello stesso scatto presenti in più formati. `IRIS` e `Iris` sono riuniti nella scheda Iris. Le denominazioni tecniche presenti nei nomi file sono rese leggibili, per esempio “LantanaWoodAlta” diventa “Lantana Wood Alta”. “Gerbera P” e “Fresia New” conservano le indicazioni originali, senza attribuire significati non documentati.

**Mimosa:** i soli file disponibili sono documenti `.afphoto`, che il browser non visualizza. La scheda è presente con un avviso; occorre esportare una o più fotografie in PNG/JPEG per completarla. Artemisia e Dalia utilizzano le rispettive immagini PNG disponibili. Dimensioni, essenze specifiche, certificazioni, disponibilità e prestazioni non documentate non sono state inventate.

## Fonti dei contenuti

Consultate il 27 ottobre 2026:

- Storia: https://www.setasedie.it/storia/
- Lavorazioni e forniture: https://www.setasedie.it/prodotti-e-servizi-offerti/
- Presentazione aziendale: https://www.setasedie.it/
- Indirizzo, email e telefono: scheda aziendale su https://greencluster.it/s-e-t-a-s-r-l-societa-elementi-torniti-ed-affini/

I testi sono rielaborati; le descrizioni prodotto si limitano agli aspetti visibili nelle fotografie. Prima dell’uso commerciale definitivo vanno confermati con SETA recapiti, denominazioni delle varianti e categorie, oltre a eventuali informazioni tecniche e testi legali da aggiungere in funzione dell’hosting scelto.

## Aggiornamento

- Dati e descrizioni del catalogo: `content/products.json`.
- Stile: `assets/styles.css`.
- Interazioni: `assets/site.js`.
- Struttura e testi delle pagine: `scripts/build_site.py`.
- Rigenerazione HTML: `python scripts/build_site.py`.
- Controlli collegamenti, immagini e copertura catalogo: `python scripts/check_site.py`.
- Preparazione cartella per hosting: `python scripts/package_site.py`.
- Solo quando si aggiungono o si sostituiscono originali: `python scripts/prepare_assets.py`, che ricostruisce i dati dalle fotografie e richiede Pillow. Le modifiche manuali al JSON vanno prima conservate.

Per un’anteprima HTTP locale: `python -m http.server 8765 --bind 127.0.0.1`, poi aprire http://127.0.0.1:8765. Chiudere il server con Ctrl+C.

## Hosting Sites

La configurazione è in `.openai/hosting.json`. `dist` contiene esclusivamente le pagine e le risorse da distribuire; originali, controlli e file di lavoro non sono inclusi. L’accesso alla versione Sites rimane privato per il proprietario, senza accesso pubblico anonimo.
