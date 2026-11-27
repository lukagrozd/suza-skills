# Suza Records: promo feedback i grafike

Sačuvano 23. novembra 2026. Izvor: korisnik je tražio „za poslednji suzin EP izvuces feedback sa maila i sa protona”, „iskoristi sve feedbackove”, a nakon isporuke „ubaci ovo kao skill”. To je zahtev da se sačuvaju ovaj postupak i grafički primer; nije potvrda objavljivanja.

## Prikupljanje i provera

- Utvrdi konkretno izdanje po katalogu, artistu, tracklisti i aktuelnom Proton release zapisu. Najnovije izdanje može biti u preorderu. Naziv ili datum iz starog promo mejla može se razlikovati od konačnih metapodataka.
- U povezanom Gmailu traži katalog i obe varijante naziva ako postoje. Pored Inboxa proveri arhivirane poruke i `in:anywhere`, jer obična pretraga može izostaviti deo odgovora. Isključi sopstvene poslate poruke iz inventara reakcija. Prođi sve stranice rezultata i pročitaj pune odgovore: stvarni komentar može stajati i ispod citirane originalne poruke.
- Na javnoj Proton stranici konkretnog izdanja otvori **Feedback**. SoundSystem Performance prikazuje prodaju i streamove, a Promo Pool nije zamena za release feedback. Sačuvaj svaku kombinaciju artista, trake/verzije, ocene, komentara i datuma. Vizuelno proveri zvezdice; pristupačni tekst može izostaviti ocenu. Read-only DOM može otkriti prikazanu vrednost u `StarRating-rated-value-N`.
- Čuvaj izvorne citate i Gmail message ID/link ili Proton URL uz svaku stavku. Potpis, booking podaci, citirana Suza najava i automatska obaveštenja nisu feedback. Alias potvrdi iz potpisa, originalne promo liste ili pouzdanog artist profila.
- Broj poruka, broj ocena i broj jedinstvenih artista navodi odvojeno. Isti artist može odgovoriti mejlom i oceniti više traka na Protonu. Jedna osoba nije više jedinstvenih podržavalaca zbog više ocena.

## Kako koristiti sve feedbackove

Obuhvati i kratke komentare, ocene bez teksta, zahvalnice i emoji reakcije kada korisnik traži sve. Rasporedi ih tako da čitalac razlikuje muzički feedback, numeričke ocene i ostale odgovore. „Thanks for sending” ili „I will check them out soon” ne pretvaraj u „supported by”, potvrdu preslušavanja ili puštanja u setu.

- Citate prenesi verno. Prelom redova i tipografsko prilagođavanje dozvoljeni su bez promene značenja. Izdvojeni deo citata mora ostati reprezentativan; ne dopisuj pohvale ni nazive traka unutar navodnika.
- „Track 1 for me” poveži sa stvarnim redosledom poslatog promoa. Objašnjenje naziva trake stavi izvan citata.
- Ocene bez pisanog komentara prikaži kao ocene, po artistu i traci. Ocenu 4/5 ne prikazuj kao 5/5. Prazna ćelija znači da ocena nije pronađena, ne 0/5.
- Duži komentari dobijaju dovoljno prostora. Dodaj slajdove umesto smanjivanja fonta do nečitljivosti. Broj slajdova zavisi od količine materijala.
- Administrativne dopune i prijave problema sa downloadom sačuvaj u izvornoj evidenciji i radnim napomenama. Na javnoj grafici može se izdvojiti muzički deo, uz belešku da je citat skraćen. Ne tvrdi da je prijavljeni problem rešen bez provere.
- Privatne SoundCloud tokene, mejl adrese i booking kontakte izostavi iz javnih grafika i izvoznog paketa. Izvorna privatna evidencija ostaje odvojena.

## Sačuvani vizuelni primer

[Pregled SUZA039 karusela](../assets/records-promo-feedback/suza039-preview.jpg).

- Format ovog primera: 1080 × 1350, osam slajdova. To nije fiksan broj za buduća izdanja.
- Tamna podloga sa diskretnim zamućenim bojama originalnog omota, svetao tekst i ružičasta imena artista. Originalni omot ostaje neizmenjen na coveru.
- Telegraf UltraBold za naslove i imena, Regular za citate. Originalni Suza logo i „SUZA RECORDS” gore levo, katalog gore desno; tanak razdelnik, `#progresivnasuza` i naziv EP-a u footeru.
- Redosled primera: cover „EARLY FEEDBACK”; komentari za The Moon; opšti release komentari; Sound Fusion remix; matrica svih Proton ocena; puni ROB-IMPACT komentari; zahvalnice; ostale reakcije sa preorder CTA-jem.
- Čitljivost i tačnost proveri na preglednoj tabli i pojedinačnim slajdovima, naročito duge citate, tabelu ocena, dijakritiku i emoji. Font bez potrebnog znaka zahteva odgovarajući fallback, bez tofu kvadratića.
- Isporuka primera: PNG grafike, editabilni SVG sa ugrađenim fontovima/slikama, engleski caption, izvori i ZIP. SVG nije native Canva. Kada se traži Canva, koristi Canva tok i proveri native rezultat. Sam zahtev za promo grafiku ne dodaje website članak niti objavu.

## SUZA039: datirani dosije primera

Stanje prikupljeno 23. novembra 2026, ne trajni live broj feedbackova:

- Konačan naziv: **Audiologs, The Moon & the Sun**, SUZA039. Promo mejl nosio je naslov The Sun & The Moon. Proton je potvrdio izlazak 27. novembra 2026.
- Mejl: 19 poruka od 18 artista, uključujući Mjinu administrativnu dopunu. Proton: 20 ocena od **10 artista**, od toga 17 × 5/5 i 3 × 4/5, uz četiri pisana komentara. Ranija međuporuka pogrešno je navela devet Proton artista; konačna evidencija i matrica imaju deset.
- Daria Fomina je prisutna na oba izvora. Ukupno je 27 jedinstvenih artist imena preko oba izvora, ne 38 ili 39 potvrđenih podržavalaca.
- [Proton feedback](https://www.protonradio.com/releases/333953/the-moon-the-sun/feedback) i [Beatport](https://www.beatport.com/release/the-moon-the-sun/7701992).
- Lokalni paket je u `output/suza039-feedback-2026-11-23/` u Suza radnom projektu: `build.py`, `feed/`, `editable/`, `preview.jpg`, `proton-evidence.json`, privatni `email-evidence.json`, `READ-ME.txt`, `instagram-caption.txt` i `SUZA039-All-Feedback-Graphics.zip`. Za ponovno izvođenje proveri putanje i dostupnost Pillow/fontova; skripta je konkretan release primer, ne generički alat.
- Sačuvan je lokalni grafički primer na korisnikov zahtev. Nisu potvrđeni Canva import, upload, zakazivanje ili javna objava.
