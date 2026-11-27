# Arhiva, jezici i izdvojeni ID Finder

Potvrđeno 27. novembra 2026. u ovom chatu. Korisnik je tražio obnovu intervjua, galerija i starih vesti/događaja, španske verzije, uklanjanje srpskog i zatim: „skloni tih 86 ID Finder postova skroz sa Suza sajta i sacuvaj ih posebno za drugi projekat”. Na kraju je izričito zatražio ažuriranje skilla. Brojevi su datirani rezultati; pri novom radu proveri živo stanje.

## Pravila za nastavak

- ID Finder pripada drugom projektu. Ne vraćaj njegove objave na Suza sajt tokom buduće obnove arhive i ne uključuj ih u Suza EN/ES pokrivenost. Ova referenca pokriva granicu prema Suza sajtu, ne uređivački rad drugog projekta.
- Razlikuj obrisanu objavu od postojeće objave bez kategorije, nepovezanog prevoda i zastarelog keša. U ovoj obnovi veliki deo „nestalog” sadržaja postojao je u WordPressu, ali nije bio vidljiv u javnim rubrikama. Ne pravi duplikat pre provere ID-ja, URL-a, statusa, kategorija i WPML veze.
- Jednak broj kartica nije dokaz da postoji prevod. Španski Read je ranije prikazivao i engleski zamenski sadržaj. Proveri povezani, objavljeni ES post, stvarni naslov/tekst i javnu adresu. Za poređenje arhiva koristi skupove izvornih ID-jeva i kanonskih URL-ova, uz eksplicitna izuzeća za drugi projekat.
- Broj svih WP postova nije broj Read članaka. Galerije i Diary imaju svoje prikaze; jedna objava može pripadati i Read-u i galeriji. Ne sabiraj rubrike kao da su disjunktne i ne obećavaj podudarnost svih WordPress tipova sadržaja na osnovu provere članaka.
- Pri obnovi sačuvaj originalne datume, autore, EN adrese, odgovore sagovornika, trackliste, fotografije i kredite. Nedostajuću fotografiju ne zamenjuj izmišljenom. Posle promena kategorija ili jezičkih veza očisti relevantan keš i proveri obične anonimne javne URL-ove, ne samo prijavljeni prikaz ili adresu sa dodatim query parametrom.
- Srpski je isključen kao aktivni jezik. To ne znači da su svi istorijski SR zapisi obrisani iz baze. Pre brisanja medijskih zapisa proveri zajedničke datoteke i reference u EN/ES sadržaju; oznaka jezika nije dokaz da je fotografija nekorišćena.

## Potvrđeno stanje posle izdvajanja

| Obuhvat | EN | ES |
|---|---:|---:|
| Objavljeni Suza postovi | 178 | 178 |
| Članci u javnom Read katalogu | 141 | 141 |
| Foto-albumi | 29 | 29 |

- Svih 56 intervjua iz dostavljenog spiska je prisutno i prevedeno. Prvih 16 obnovljeno je i urednički/SEO sređeno; dodatnih devet intervjua vraćeno je pravilnim kategorijama. Ne tvrdi da je u toj drugoj operaciji prepisan ceo tekst.
- Naknadno dodato 38 stvarnih ES prevoda: jedan Burning Man stream, devet Progressive Diary stranica i 28 albuma. Ranije preveden 29. album dobio je i povezanu kategoriju Galería. Nijedan objavljeni ES post nije ostao bez kategorije ili u Sin categorizar.
- Galerija prikazuje ukupno 1.247 fotografija. Dve fotografije iz Buba & Hobin Rude albuma, medijski ID-jevi 14104 i 14102, nedostajale su već u staroj arhivi. Ne prikazuj ih kao vraćene.
- WPML aktivni jezici: English i Spanish. Dodatak „Srpski prevod na latinici” je deaktiviran. Javna `/sr/` ruta vraća 404. Istorijski SR zapisi su sačuvani: od 3.288 medijskih zapisa, 3.209 deli datoteke sa EN/ES medijima. Nije izvršeno masovno trajno brisanje SR podataka.

### Šta znači „sve iz HTML-a”

Sačuvani `website-redesign-2026/dist/read-data.js` sadrži 133 članka. Svih 133 izvornih ID-jeva nalazi se u sadašnjem EN i ES Read katalogu. Širi stari izvoz `audit-2026-11-20/seo-restructure/live-posts-before.json` ima 262 zapisa, ali 260 različitih javnih adresa. Dva duplirana zapisa dele adresu sa aktivnim intervjuom:

- Miloš Miladinović: stari duplikat 5331, aktivni EN 5329, ES 22188.
- Navar: stari duplikat 8714, aktivni EN 8668, ES 22150.

Od 260 starih različitih adresa, 174 pripadaju Suza sadržaju i imaju EN/ES verzije. Ostalih 86 pripada ID Finderu i sada su namerno uklonjene. Ne proglašavaj te uklonjene URL-ove novom greškom migracije. Četiri Suza posta dodata posle tog izvoza daju sadašnjih 178. Ova potvrda ne predstavlja zaseban audit svih proizvoda, stranica, podcast zapisa ili drugih WP tipova sadržaja.

## Prikaz i provera novih prevoda

- Postojeći dodatak Suza Photo Archive je ažuriran na 1.0.4. Izvor: `website-redesign-2026/wordpress/suza-gallery/`, uključujući `language-repair.php`. Pre sledećeg ažuriranja pročitaj aktuelni kod, ne vraćaj stari ZIP.
- Španski adapter koristi `_suza_es_source` i `_suza_es_draft` (`article`, `album`, `video`) uz stvarnu WPML vezu. Sama oznaka jezika ranije nije bila dovoljna za novi izgled i kartice. Obična buduća WPML čuvanja albuma i Diary stranica sada registruju odgovarajući tip; Read članci imaju raniji adapter opisan u WordPress referenci.
- Stare javne španske galerijske/video-rute `/es/galeria/.../` i `/es/ver/.../` ostaju kanonske. Normalni WPML linkovi novih albuma/video-prevoda preusmeravaju na njih. Prati stvarni javni redirect i canonical; ne nagađaj špansku adresu niti smatraj uredno preusmerenje nedostajućim prevodom.
- Diary plejer učitava iframe tek posle klika na „Ver episodio”. Proveri `data-video`, originalni YouTube ID i otvaranje plejera; odsustvo iframe-a u početnom HTML-u nije dokaz da snimak nedostaje. Prevod stranice ne znači da snimak ima španske titlove.
- Alat „Suza Translation Repair” je napravljen za konkretnu proverenu grupu od 38 prevoda, sa privatnim backupom i proverom nepromenjenih EN izvora. Nije opšti alat za ponovno masovno objavljivanje arhive niti potreban korak za svaki novi članak.

## ID Finder: izdvajanje je završeno

Svih 86 postova premešteno je u WordPress korpu; korpa nije ispražnjena. Provereno je svih 86 starih javnih adresa: 404/410. Nema ih u javnom REST katalogu ni u `post-sitemap.xml`. WP Rocket keš je očišćen. Pre toga su brojevi bili 264 EN / 178 ES, upravo zbog ovih 86 EN postova; posle izdvajanja su 178 / 178.

Zasebna arhiva sadrži 86 originalnih postova, 79 originalnih fotografija, WordPress WXR sa postovima i attachment zapisima, JSON, metapodatke, trackliste, datume, autore, tagove, SHA-256 manifest i lokalni HTML pregled. Fotografije na Suza serveru nisu brisane jer mogu biti zajedničke. Video/audio ostaju originalni spoljni linkovi; njihove datoteke nisu preuzimane. Nijedan drugi projekat nije kreiran niti je ova arhiva tamo objavljena.

## Dokazi i mesto nastavka

Putanje su relativne u odnosu na Suza projekat `/Users/lukagrozd/Documents/ChatGPT/Suza/`:

- `output/site-archive-restored-2026-11-27/VRACENO.md` i `backup-comparison.json`: obnova kategorija i potvrda očuvanog sadržaja/identiteta.
- `output/spanish-completion-2026-11-27/ZAVRSENO.md`, `FINAL-VERIFICATION.json`, `38-live-pages-verified.json`: španska dopuna i javne provere.
- `output/html-completeness-2026-11-27/PROVERA.md` i `COMPARISON.json`: poređenje HTML-a, duplikata i tadašnjih brojeva. Ovaj izveštaj prethodi uklanjanju ID Findera.
- `output/ID-Finder-Archive-86-posts-2026-11-27.zip`: završna zasebna arhiva za drugi projekat, ZIP proveren.
- `output/id-finder-separated-2026-11-27/`: raspakovana arhiva; `REMOVAL-VERIFIED.json` i `public-86-url-checks.json` potvrđuju uklanjanje. Ovo je završno stanje posle prethodnih audita.
