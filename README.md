# DesignLayout

Integrazione per Home Assistant che aggiunge una scheda a schermo intero in stile Echo Show 5. Pagine e dispositivi si compongono dall'editor visuale, senza scrivere codice.

## Installazione con HACS

1. HACS → tre puntini in alto a destra → **Repository personalizzati**.
2. Incolla l'indirizzo di questo repository, scegli il tipo **Integrazione**, poi **Aggiungi**.
3. Cerca **DesignLayout**, scaricala e riavvia Home Assistant.
4. **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → DesignLayout**.
5. Ricarica la pagina del browser.

La scheda viene caricata da sola: non serve aggiungere risorse alla plancia.

## Uso

Crea una vista di tipo **Pannello (scheda singola)**, poi **Aggiungi scheda → DesignLayout**. La scheda propone da sola alcune pagine con i dispositivi che trova.

### Tipi di pagina

| Tipo | Cosa mostra |
| --- | --- |
| Dispositivi | Riquadri a scelta, con pulsanti di gruppo facoltativi |
| Robot | Mappa, stanze da pulire in ordine, avvio, pausa, base |
| Consumi | Potenza dal vivo e grafico per giorno, settimana, mese |
| Allarme | Stato, modalità e tastierino per il codice |
| Previsioni | I prossimi 5 giorni |

### Riquadri

Luci, interruttori, tapparelle, telecamere, termostati, robot, lettori musicali, serrature, pulsanti, scene, script, sensori. Aspetti disponibili, in base al dispositivo: comandi, interruttore, valore, valore con barra, icona OK / KO.

## Limiti

- La scelta delle stanze funziona con i robot Dreame (integrazione `dreame_vacuum`).
- I grafici dei consumi usano le statistiche di Home Assistant: serve un sensore di energia con classe di stato `total` o `total_increasing`.
- I testi della scheda sono in italiano.
