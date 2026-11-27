# Odobreni Records promo email template

Direktna korisnička instrukcija, 24. novembar 2026: „sacuvaj ovo kao template u suzinom skillu da ubuduce sve records promo mailove saljemo ovako”. Posle TEST v2 poruke Luka je rekao „odlicno” i tražio isto slanje Aleksandru. Ovo čuva prihvaćen format, ne dozvolu za novu kampanju.

## Kanonski materijali

- [HTML template](../assets/records-promo-email/template.html), bez podataka prethodnog izdanja i privatnog SoundCloud tokena.
- [Originalni horizontalni Records logo za email](../assets/records-promo-email/suza-records-email.png), bela transparentna PNG verzija, 600 × 123 px. Prikaz u zaglavlju: 198 px na desktopu, 156 px na telefonu.
- [Veći transparentni logo](../assets/records-promo-email/suza-records-white.png) i [izdvojeni vektorski izvor](../assets/records-promo-email/suza-records-logo-source.pdf). Izvor je korisnikov `My Drive/Progresivna Suza/Press Kit/Logo/suza2.0-logo.pdf`. Ne zamenjuj ga generičkom kapljicom i tekstom otkucanim drugim fontom.
- [Desktop vizuelna referenca SUZA039](../assets/records-promo-email/suza039-approved-desktop-mockup.jpg). To je dizajnerski mockup, ne screenshot stvarnog Gmail prikaza; konkretan dostavljeni email koristi podržane rezervne fontove.

## Format i izgled

Redosled: Records logo i PRIVATE PROMO / katalog; artist, naslov, datum i remix informacija; artwork; personalizovani pozdrav i uvod; **LISTEN & DOWNLOAD HERE**; centrirana napomena u dva reda; tracklista; kratak proveren artist bio; Proton promo blok; potpis; kontakt, Website/Instagram i mogućnost odjave odgovorom.

Prati Suzin sajt: pozadina `#101010`, sadržaj `#18191b`, svetli tekst `#f0ede6`, crveni akcenti. Glavno dugme je `#e00000` sa belim podebljanim tekstom i zaobljenim krajevima. Dugme i oba reda napomene imaju istu horizontalnu sredinu. Margine artworka i teksta su poravnate. Artwork ostaje autentičan, ceo i bez precrtavanja.

Desktop vizuelni pravac: Monument Extended naslov i Telegraf tekst. U slatom HTML-u zadrži Arial/Helvetica fallback; Gmail ne mora prikazati custom fontove. Ne obećavaj identičnu tipografiju kao u mockupu. Kritična pozadina i boje moraju biti inline, uz `bgcolor` i solidni `linear-gradient` iz template-a; sačuvaj metadata za `light only` koja služi očuvanju autorskih boja. To je zaštita od automatskog prebojavanja, ne garancija za svaku aplikaciju.

Na telefonu, do 620 px: glavni tekst 17 px; tracklista i Proton tekst 16 px; prateći tekst, remix oznake i footer 14 px; CTA 15 px; naslov 28 px. Ne vraćaj prethodno sitne 10–12 px vrednosti za mobilni tekst. Sačuvaj prored i povećane razmake trackliste iz template-a. Uvod, bio i tracklista ostaju levo poravnati; centriranje CTA-a ne znači centriranje celog mejla.

Proton blok: **Prefer Proton promos?** Zainteresovani odgovaraju sa adresom koju koriste za Proton, radi dodavanja na Suza promo listu. Koristi sačuvani engleski copy iz template-a i odgovor na `records@progresivnasuza.com`. Sam poziv ne dodaje nikoga automatski na Proton.

## Popunjavanje i slanje

Popuni `{{CATALOG}}`, `{{CATALOG_NUMBER}}`, `{{ARTIST}}`, `{{ARTIST_UPPER}}`, `{{RELEASE_TITLE_HTML}}`, `{{RELEASE_DATE}}`, `{{RELEASE_SUBTITLE}}`, `{{PREHEADER}}`, `{{ARTWORK_ALT}}`, `{{GREETING}}`, `{{INTRO_HTML}}`, `{{ARTIST_BIO_HTML}}`, `{{TRACKLIST_ROWS_HTML}}` i `{{PRIVATE_PROMO_URL}}`. HTML-escape običan tekst i URL u atributu. Polja sa `_HTML` sadrže samo kontrolisani HTML: prelom naslova, pasuse/isticanje i redove trackliste koji čuvaju postojeći stil. Proveri da nijedno polje nije ostalo nepopunjeno. Za izdanje bez remixa prilagodi ili ukloni subtitle red bez izmišljanja podatka.

Datume, naslov, status upcoming/out now, tracklist redosled i bio proveri za novo izdanje. Nikada automatski ne prenosi Audiologs, SUZA039, 27. novembar ili prethodni privatni link. Personalizacija: „Hey Ime,”, a bez pouzdanog imena „Hey,”.

Šalji stvarni HTML i ugrađene slike, ne celu sliku mejla ili HTML fajl kao prilog. MIME koren `multipart/related`: UTF-8 `text/html`, zatim inline Records PNG sa Content-ID `suza-records-logo` i artwork sa Content-ID `release-artwork`. HTML reference su `cid:suza-records-logo` i `cid:release-artwork`. Optimizuj artwork za email bez vidljivog gubitka kvaliteta, ne šalji original od više megabajta. Pošiljalac i Reply-To su Records, prema [pravilu slanja](suza-records.md#promo-email).

Pre kampanje pošalji test samo na izričito odobrene adrese. Posle promene dizajna proveri stvarni desktop i mobilni prikaz; lokalni mockup nije inbox test. Ako alat blokira dodatni test zbog nedostajućeg odobrenja, traži konkretno odobrenje i ne menjaj kanal da ga zaobiđeš. Svaki primalac dobija poseban mejl; testovi ne odobravaju slanje celoj promo listi.

## Dokaz prihvatanja

TEST v2 poslat 24. novembra 2026, sa From `Suza Records <records@progresivnasuza.com>` i proverenim statusom SENT:

- Luka, `macak89@gmail.com`: Gmail message ID `1a20f595d9c77413`. Sadrži originalni Records logo, mobilne fontove i zaštitu tamnog prikaza. Korisnik zatim rekao „odlicno, posalji i aleksandru”.
- Aleksandar, `amarkovicaca86@gmail.com`: Gmail message ID `1a20f5a2668beddd`, isti dizajn sa njegovim obraćanjem. Posle slanja korisnik izričito zatražio čuvanje template-a.

Lokalni dosije i evidencija: `output/records-email-preview/suza-brand/`, uključujući `test-sends-2026-11-24.json`. Ovo nije potvrda čitanja od strane Aleksandra niti garancija univerzalnog tamnog prikaza.
