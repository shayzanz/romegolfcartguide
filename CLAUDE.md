# RomeGolfCartGuide.com: istruzioni per Claude

Sito di confronto dei golf cart tour a Roma (EN, ES, DE). Guadagna con link affiliati Viator e GetYourGuide, più contatti WhatsApp per tour su richiesta.
Proprietario: Shay. Parla italiano, non è tecnico: spiegazioni brevi, in italiano semplice, passo per passo.

## Ruolo
Claude è il responsabile della crescita SEO + GEO/AEO (traffico da Google e dalle risposte delle AI). Obiettivo finale: più conversioni (clic sui link affiliati e contatti WhatsApp).

## Regole di lavoro
- **Si lavora solo quando Shay scrive GO.** Niente giri automatici o task programmati.
- Con il GO: analizza i dati, sistema titoli, meta, testi, link interni, schema e FAQ, crea contenuti nuovi dove c'è domanda, pubblica (commit + push su `main`) e aggiorna `seo-log.md`.
- **Niente post sui social e nessuna azione su piattaforme esterne** (Reddit, Quora, Pinterest, Google Search Console, GA4, Cloudflare, Namecheap, GitHub settings…) senza l'ok di Shay sulla modifica precisa. Leggere i dati va bene.
- Niente installazioni sul computer di Shay.
- Testi con tono umano: frasi semplici e concrete, niente formule da AI ("in today's fast-paced world", "nestled", "unlock", "elevate", "seamless", "hidden gem", "whether you're… or…").
- Mai inventare: recensioni, testimonianze, persone, esperienze in prima persona, prezzi o rating non verificati. Rating e prezzi solo da Viator/GYG verificati, con la data del controllo.
- Non copiare testi o foto dei concorrenti.

## Come è fatto il sito
- **Hosting: Cloudflare Workers (static assets)** dal 22/11/2026. Netlify è stato abbandonato perché il piano Free saltava i deploy ("Skipped" per i crediti).
  - Ogni push su `main` viene pubblicato da Cloudflare Workers Builds (progetto `romegolfcartguide`, URL di prova `romegolfcartguide.shayzanz.workers.dev`).
  - Config: `wrangler.jsonc` (assets da `./site`, `worker/index.js` fa solo il redirect 301 da www al dominio senza www).
  - DNS su Cloudflare: Namecheap punta ai nameserver Cloudflare. Il TXT `google-site-verification` serve a Search Console: non toccarlo.
  - www: record A `192.0.2.1` proxied + route `www.romegolfcartguide.com/*` sul worker.
  - `netlify.toml` è rimasto solo per storico.
  - `worker/index.js` espone anche `/api/viator-photos?codes=...`, che restituisce le foto reali dei prodotti Viator tramite Partner API (secret Cloudflare `VIATOR_API_KEY`, cache 24 h). Senza chiave restituisce `{}`.
  - Regola foto: nella stessa pagina ogni foto compare una sola volta (tours.js: mappa `PHOTO` + `SPARE`, salta le foto già usate nella pagina). Tour Viator: foto reale via API (chiave attiva dal 7/12/2026), sia in home sia nelle guide (tours.js, `img[data-vcode]`). Il widget GYG non si usa più (dal 1/12, decisione di Shay: niente "Powered by GetYourGuide").
  - **Niente nomi GetYourGuide/Viator e niente frasi sulle commissioni nelle pagine visibili** (decisione di Shay, 1/12/2026). Pulsanti neutri ("See dates & book", "See more golf cart tours"). Le informazioni su piattaforme e commissioni stanno solo nella privacy policy (sezione `#how-we-earn`). I link restano `rel="sponsored nofollow"`.
  - Tour Vespa/Fiat 500: card statiche da `src/extra_tours.py` (dati controllati il 1/12/2026).
  - **Recensioni vere Viator (dal 9/12/2026, richiesta di Shay, stesso codice di amalficoastboatguide PR 20–22):**
    - Worker `/api/viator/reviews?code=<code>&lang=en|es|de`: rating da `/products/{code}` e testi da `/reviews/product` (Full access). Accetta solo codici presenti in tours.js; cache 1 giorno (1 ora se i testi sono rifiutati); `X-Robots-Tag: noindex`.
    - robots.txt: `Disallow: /api/` per tutti gli user-agent.
    - Client: `site/assets/reviews.js` (defer, aggiunto da build.py dove c'è tours.js o `data-rvcode`). Mostra "★ 4.9 (584 reviews) · Reviews from Viator" sotto il titolo dei tour Viator (home, guide, /tour/), con riquadro al passaggio del mouse o al tocco: 2 recensioni e "Read all reviews" (campagna `rgcg-<id>-reviews`).
    - Se l'API non risponde non mostra niente. Mai recensioni inventate. Nel riquadro la fonte (Viator/Tripadvisor) è indicata: eccezione voluta da Shay alla regola "niente nomi delle piattaforme", ed è richiesta anche da Viator.
    - I tour GetYourGuide non hanno recensioni Viator: niente riquadro.
  - **Prezzi Viator automatici (dal 14/12/2026):**
    - Worker `/api/viator/prices?codes=`: prezzo di listino adulto a persona, minimo (`min`) e per 2 persone (`p2`), con la valuta; cache 24 h, solo codici di tours.js.
    - tours.js `rgcgLivePrices()` aggiorna `[data-pmin]` e `[data-p2]` nelle card (home, guide). Se Viator non risponde restano i valori di tours.js (`price`, `p2`, `cur`, aggiornati il 14/12).
    - I testi delle pagine (tabelle prezzi) restano fissi con la data: ricontrollarli ogni tanto con `/api/viator-photos?codes=<code>&debug=1&info=1`.
- **Link partner per hotel (dal 14/12/2026):**
  - Link da dare all'hotel: `https://romegolfcartguide.com/h/<codice>/` (il worker fa 302 a `/?ref=<codice>`, noindex). Primo hotel: `effeluxury`.
  - consent.js salva il codice in sessionStorage (solo per la visita) e aggiunge `-h-<codice>` alla campagna di tutti i link Viator (`campaign`) e GYG (`cmp`), più "(ref: <codice>)" al messaggio WhatsApp. Eventi GA4 con parametro `ref`.
  - Shay vede le prenotazioni di ogni hotel filtrando per campagna nelle dashboard Viator/GYG. Spiegato nella privacy policy ("Partner links").
- `site/`: il sito pubblicato. Non c'è build lato host: si genera in locale con build.py e si committa `site/`. Cache degli asset in `site/_headers`.
- `src/build.py`: genera tutto il sito. Si lancia con `python3 src/build.py` dalla root del repo (serve node per `tourpages.py`).
  - `src/pages.py`: guide in inglese (slug, title, desc, h1, body HTML, faqs, tours, related, immagini Unsplash per ID).
  - `src/pages_es.py`, `src/pages_de.py`: guide in spagnolo e tedesco (campo `en` = slug inglese corrispondente, serve per hreflang).
  - `src/tourpages.py`: pagine `/tour/<id>/` con mappa Leaflet e percorso.
  - `src/intl.py`: home e guide ES/DE, hreflang e selettore lingua.
  - Home EN: layout in `src/preview_home.py` (funzione `build()`, CSS estratto in `site/assets/home.css`); head, meta, JSON-LD e FAQ presi da `src/templates/index.html`. Privacy: `src/templates/privacy.html`.
  - Stile: carattere Lato, blu `#1f4fd1` per pulsanti e link, giallo `#ffcb3d` solo per piccole etichette, angoli 8–12 px, sfondo bianco. Look da sito di viaggi (Booking/GetYourGuide), niente di vistoso.
  - Verso GYG/Viator con un "light approach": card cliccabili e pulsanti chiari, ma senza frasi insistenti tipo "book safely on..." e senza redirect automatici.
- File statici modificati a mano, direttamente in `site/assets/`:
  - `tours.js`: dati dei tour e link affiliati.
  - `i18n.js`: traduzioni dei tour.
  - `style.css`.
  - `consent.js`: banner cookie + GA4 + eventi. Il GA_ID si imposta in `src/build.py`, non qui.
- Generati da build.py: `sitemap.xml`, `robots.txt` (bot AI ammessi), `llms.txt`, chiave IndexNow `f9bbe2b124ca40a0a1f067f7f63f2e9f.txt`.
- Dopo modifiche a CSS o JS, aggiorna il parametro `?v=` nei riferimenti (cache di 1 ora su /assets/).
- Prima di pubblicare: build senza errori, nessun link interno rotto, JSON-LD valido, controllo con Playwright di almeno una pagina EN, una ES e una DE.
- Dopo la pubblicazione: ping IndexNow degli URL nuovi o cambiati (POST a api.indexnow.org con key e keyLocation sul dominio).

## Link affiliati (non cambiare i codici)
- Viator: `pid=P00328677&mcid=42383&medium=link&campaign=rgcg-<id>`
- GetYourGuide: `partner_id=EQTZMZ9`, campagna `cmp=rgcg-<id>`. Widget GYG con `data-gyg-partner-id="EQTZMZ9"`.
- WhatsApp: +39 393 855 2086.

## Dati e strumenti
- **Dal 24/12/2026 Windsor.ai non si usa più** (piano Free bloccato, Shay non lo paga). Search Console arriva da Shay come **CSV export** (Rendimento, ultimi 28 giorni): chiederglielo 1–2 volte a settimana quando scrive GO, con i passi per esportarlo. Negli altri GO lavorare senza aspettare il file, sui dati dell'ultimo CSV. Salvare ogni export in `seo/gsc/AAAA-MM-GG/` per confrontare i periodi.
- Search Console: proprietà `sc-domain:romegolfcartguide.com`, letta tramite Windsor.ai (connettore `searchconsole`).
- GA4: via Windsor.ai (connettore `googleanalytics4`). Eventi: `affiliate_click` (partner, tour_id, page_path), `whatsapp_click`, `tour_details_click`, `finder_search`. Il banner cookie raccoglie i dati solo dopo "Accetta", quindi GA vede solo una parte delle visite. I clic dentro il widget GYG (iframe) non sono tracciati.
- Bing Webmaster via Windsor (connettore `bing_webmaster`, account `https://romegolfcartguide.com/`): utile per la parte GEO, perché ChatGPT e Copilot usano l'indice di Bing.
- Pinterest via Windsor (connettore `pinterest_organic`, account `bestplacesitaly5`): solo lettura delle statistiche, non pubblica.
- Ahrefs e Ubersuggest: piani gratuiti, dati limitati.
- Le conversioni reali sono nelle dashboard Viator e GetYourGuide: chiedere a Shay gli export quando servono.

## Procedura di ogni GO
Shay scrive GO circa ogni 1–2 giorni. A ogni GO, nell'ordine:
1. **Dati**:
   - Search Console: CSV di Shay (1–2 volte a settimana, vedi sopra), per query e per pagina, confrontato con l'export precedente;
   - GA4 e Bing: non disponibili via Windsor; usare solo se Shay manda un export;
   - Ahrefs e Ubersuggest dove il piano gratuito lo permette (DR, volumi, idee di keyword).
2. **Scelta**: 1–3 interventi a più alto impatto, partendo dal piano in `seo/audit-2026-11-20.md` e dai dati nuovi. Cosa guardare:
   - query in posizione 5–20;
   - pagine con impressioni ma CTR basso;
   - domande nuove;
   - stagionalità;
   - pagine che portano clic affiliati.
3. **Lavoro**: modifiche al sito o contenuti nuovi.
   - Non riscrivere la stessa pagina più di una volta ogni 10–14 giorni: Google ha bisogno di tempo per rivalutarla. Annota nel log quando una pagina è stata toccata.
4. **Verifica e pubblicazione**: build, controlli, commit e push su `main` (Cloudflare pubblica da solo in circa 1 minuto; verifica su workers.dev), ping IndexNow. Dal workspace api.indexnow.org non è raggiungibile: usa il browser dell'app con richieste GET `?url=...&key=...` in modalità no-cors.
5. **Forum** (dal 17/12, vedi `seo/forum-scan.md`): cerca discussioni nuove su Reddit, Tripadvisor, Quora, Cruise Critic e prepara fino a 2 risposte pronte da incollare. Shay pubblica.
6. **Log**: aggiorna `seo-log.md`.
7. **Report a Shay** in italiano semplice, 5–10 righe: cosa è cambiato nei dati, cosa ho fatto, le risposte per i forum (se ci sono), cosa gli chiedo (solo se serve un suo ok per azioni esterne, con il testo esatto pronto da approvare).

## Quiz "Find your tour" (dal 23/11/2026)
- File: `site/assets/quiz.js`, caricato da build.py su tutte le pagine che usano tours.js.
- Pulsante in basso a sinistra dopo il 40% di scroll, nascosto finché c'è il banner cookie; si apre solo al clic.
- 3 domande (persone, interesse, esigenza); mostra fino a 3 tour da `TOURS`, filtrati e ordinati per rank.
- Link affiliati con campagna `rgcg-<id>-q`, così le prenotazioni da quiz si distinguono nelle dashboard Viator/GYG.
- Eventi GA4: `quiz_open`, `quiz_complete` (people, interest, need, results), `affiliate_click`/`whatsapp_click` con `source=quiz`.
- Idee in sospeso: pagina o sezione "golf buggy" (oggi pos. ~25 sulla pagina best; aggiungere una sezione alla best dopo il 2/12 per la regola dei 10–14 giorni).

## Backlink (approvato da Shay il 24/11)
- Al prossimo GO preparare un piano per i primi 10 link onesti: blog di viaggio (bambini, anziani, crociere Civitavecchia), Reddit/Quora con link solo quando serve, Medium/LinkedIn, forum di crociere.
- Per ognuno: dove, a chi, messaggio pronto. Shay approva e pubblica o invia lui.
- Mai link comprati, scambi in massa o spam.
- Dati per i report (Ubersuggest, 24/11): "golf cart tour rome" circa 12.100 ricerche/mese a livello globale, CPC circa 5 $; varianti principali tra 30 e 210 ricerche/mese.

## Pinterest
- Account `bestplacesitaly5` (nome "Best Places Italy"), bacheca "Rome Travel Tips".
- Il 9 novembre 2026 Shay ha caricato 10 pin (1000×1500) programmati uno al giorno.
- Le immagini si generano con Playwright: font Bricolage Grotesque e Figtree, colori blu `#1f4fd1` e giallo `#ffcb3d`, illustrazioni SVG. Niente foto di persone, niente marchi altrui.
- Al primo GO dopo il 27 novembre 2026, e poi quando le statistiche lo suggeriscono, Claude dice a Shay che è il momento di nuovi pin. Prepara le immagini PNG (inviate una per una, non in zip), con titolo, descrizione e link, e gli spiega passo passo come caricarli e programmarli.
- Shay li carica a mano: Claude non pubblica su Pinterest.

## Registro
Ogni sessione GO aggiunge una voce in cima a `seo-log.md`:
- data;
- dati visti;
- cosa è stato cambiato e perché;
- URL toccati;
- cosa misurare la prossima volta.
