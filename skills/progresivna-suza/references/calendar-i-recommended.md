# Calendar, Recommended i dnevno istraživanje

Izvor: direktne instrukcije i korekcije korisnika u chatu Content Upload, 20. novembar 2026. Korisnik je proširio pronalaženje vesti na YouTube setove za Recommended i, kao važniji zadatak, događaje za Calendar. Početni istraživački tok je naknadno, istog dana, proširen izričitim korisničkim nalogom na automatski refresh Calendara i Recommended; vesti ostaju predlozi za pregled.

## Prioriteti i evidencija

- Redosled: **Calendar → Recommended / Suza Recommends → vesti**. Prati međunarodnu progressive i blisku underground scenu, uključujući zvanične mesečne artist turneje i promoter/venue programe. Ne nameći kvotu niti svodi vodič na Srbiju.
- Za pretragu vesti učitaj [širi urednički obuhvat od 27.11.2026.](wordpress-seo.md#širi-urednički-obuhvat-pretrage-vesti-27-novembar-2026): artisti i labeli, istorija scene, klubovi, tehnologija, regionalne priče, filmovi/knjige i muzička industrija. Albumski filter ispod ne isključuje ove nealbumske teme.
- U redovno istraživanje uključi i [pronalaženje dodatnih filmova za zajednički vodič](filmski-serijal.md#stalno-pronalaženje-filmova-i-dopuna-vodiča). To uključuje starije naslove koji još nisu u izboru; prikaži ih kao filmske preporuke za pregled, odvojeno od svežih vesti, uz postojeću deduplikaciju.
- **Muzičke vesti moraju imati jasnu vezu sa progressive house scenom i prihvaćenim Suza izborima.** Šira underground reputacija, popularnost ili novo izdanje sami nisu dovoljan razlog. Korisnik je 21.11.2026. odbacio Acid Pauli / Mystic Meltdown i Time Warp Records / Rings of Light jer nisu progressive; ne vraćaj ove teme u automatski izbor. To nije globalna zabrana svakog budućeg rada tih artista niti ukidanje dogovorenih relevantnih DJ/audio tehnoloških vesti. Ako nema dovoljno odgovarajućih novih tema, vrati kraći izbor.
- **Muzičke vesti o izdanjima: samo veliki albumi, posebno sa vinil i CD izdanjima.** Najnovija direktna korisnička korekcija, 24.11.2026, Suza Search: „necemo objavljivati mala izdanja.. samo velike albume (pogotovo sa vinil i cd izdanjima)”. Ovo zamenjuje raniji širi automatski izbor albuma i kompilacija sa izuzecima. Izostavi singlove, EP-jeve, remix pakete i male kompilacije; ni poznato ime ni fizički format sami ne dokazuju da je izdanje veliko. Veliku albumsku kompilaciju proceni prema stvarnom obimu i uredničkom značaju, bez automatskog uključivanja svakog VA izdanja. Prednost vinilu/CD-u nije apsolutni uslov: proveri i jasno navedi dostupne formate, datum izdanja i fazu prodaje. Već povučeni Cattáneo/Cass „Cut Across the Axis” i Return To Saturn/Paul Hazendonk „Atlas” ostaju izvan automatskog izbora. Calendar, kompletni video setovi i relevantne kulturne/tehnološke teme ostaju u svom dogovorenom obuhvatu.
- **Ne objavljuj niti predlaži prenošenje/preradu tuđih intervjua kao Suza članaka.** Direktna korisnička instrukcija, 24.11.2026: „necemo objavljivati tudje intervjue”. Ovo važi i za ranije sačuvane intervju kandidate, uključujući Agoria / Balance, Quivver / Electronic Groove i Eelke Kleijn / Electronic Groove. Mogu poslužiti kao trag do nezavisne primarne objave, ali nisu predlozi za preuzimanje intervjua. Sopstveni Suza intervjui ostaju poseban format.
- Raspored potvrđen u automatizaciji `suza-dnevni-izbor-vesti`: 09:00, 15:00 i 21:00 Europe/Belgrade, naziv „Suza: Calendar i setovi auto-refresh”. To je snapshot od 20.11.2026; pre promene proveri stvarnu automatizaciju i ne pravi duplikat.
- Pre novih predloga proveri živi sajt, prethodne izbore i korisnička odbijanja. Čuvaj odvojene izveštaje `HHMM.md` i `HHMM.json` u `output/event-discovery/YYYY-MM-DD/`, `output/recommended-sets/YYYY-MM-DD/` i postojećem `output/daily-news/YYYY-MM-DD/` unutar Suza projekta. Sačuvaj ranije provere i kumulativni dnevni indeks; evidencija sadrži ključ/video ID, izvor, vreme provere i status. Za vesti zadrži `output/daily-news/processed-topics.jsonl`; ostale rubrike koriste `processed-records.jsonl`.
- Proveri i prethodne scratch rezultate kada kanonska evidencija nedostaje: u ovoj sesiji korišćeni su `/private/tmp/suza-daily-news-2026-11-20/` i `/private/tmp/suza-recommended-sets-2026-11-20/`. Ne proglašavaj njihove teme novim samo zato što još nisu prenete u glavni ledger. Ako kanonski direktorijum nije upisiv, sačuvaj u dozvoljeni scratch i prijavi stvarnu lokaciju.
- Rutinske provere bez značajnih novih rezultata ostaju tihe prema pravilima automatizacije. Prijavi kvalitetne nove predloge, bitne korekcije ili ograničenje koje zahteva korisnikovu pažnju. Priprema, privatni izbor, odobren unos i potvrđena javna objava su različiti statusi. Ne menjaj Eminu tabelu niti kontaktiraj druge ljude u ovom toku.

### Isporuka rezultata i nastavak pretrage

Dopuna 21. novembra 2026, iz razgovora u kom je korisnik pitao gde su rezultati potrage i kada će ih dobiti, pa zatražio procenu dopune skilla:

- Kada korisnik traži rezultate tekuće pretrage, prikaži već pronađene kandidate sa direktnim izvornim linkovima, odvojeno Calendar, Recommended i vesti. Za svaki jasno navedi da li je pronađen, proveren, spreman za unos ili javno objavljen, uz konkretan preostali nedostatak. Nemoj odgovor svesti na raspored automatizacije ili obećanje naknadne isporuke.
- Ako je obrada prekinuta ili nedovršena, sačuvaj delimične rezultate i mesto nastavka u odgovarajućim datiranim izveštajima. Odvoji potvrđene činjenice od otvorenih provera; nedovršenu obradu ne označavaj kao uspešno završenu proveru.
- Kratko pitanje, ispravka reči ili drugi usputni zahtev ne otkazuje započetu potragu. Posle odgovora nastavi taj posao u okviru postojećeg ovlašćenja, osim kada ga korisnik zaustavi ili zameni. Rezultate tekućeg rada isporuči po završetku, bez čekanja sledećeg zakazanog termina; rutinske prazne provere i dalje ostaju tihe.

## Prošireni izvori za Suza Search, 24.11.2026.

Direktan korisnički zahtev u Suza Search chatu: proširiti progressive izvore, posebno manje labele i regionalne medije, da se ne ponavljaju samo isti sajtovi. Korisnik je potom posebno naveo Progressive Astronaut, Klubsku Scenu, Grotto i Clubber. Ovo dopunjava postojeće međunarodne i primarne izvore; raspored i ovlašćenja ostaju isti.

### Mediji

| Izvor | Šta proveravati | Provera pristupa 24.11.2026. |
| --- | --- | --- |
| [Progressive Astronaut](https://progressiveastronaut.com/) · [News](https://progressiveastronaut.com/category/news/) | Progressive intervjui, label priče, veća izdanja; mnogo premijera singlova treba filtrirati. | Indeks pretrage potvrđuje relevantan sadržaj; direktna početna i News stranica vraćale su timeout. Nije potvrđeno da je pregledan aktuelan puni sadržaj. |
| [Klubska Scena](https://www.klubskascena.hr/) | Hrvatska i region: Calendar, intervjui, klupska kultura, relevantna izdanja. | Otvorena početna i konkretan Cattáneo/Future Scope članak iz 2026. Širi elektronski portal, primeniti Suza filter. |
| [Grotto](https://bgdgrotto.com/) · [Vesti](https://bgdgrotto.com/vesti/) | Srbija i region: najave, intervjui, house kultura i muzička tehnologija. | Otvorena početna sa stavkom od 24.11.2026. i konkretan Digweed/Guy J članak od 11.08.2026. Početna je bila svežija od indeksirane Vesti stranice. |
| [The Clubber](https://www.clubber.rs/) | Srbija i region: vesti, intervjui i recenzije relevantnih artista. | Otvorena početna sa stavkom od 24.11.2026. i Hobin Rude / First Breath recenzija. Neke rubrike na početnoj imaju stare stavke; datum čitati iz konkretnog članka. |
| [Mixmag Adria](https://mixmagadria.com/) · [Glazba](https://mixmagadria.com/glazba) | Regionalni programi, intervjui i albumske vesti. | Otvorene početna i Glazba; vidljive aktuelne novembarske najave. Širi žanrovski opseg, bez automatskog prenošenja svih tema. |
| [DJ Mag Latinoamérica](https://djmagla.com/) | Argentina i Latinska Amerika: progressive artisti, turneje, veliki nastupi i intervjui. | Otvorena početna i konkretan članak o Cattáneovom Sunsetstrip Buenos Aires 2027. Datume događaja potvrditi primarno. |

### Dodatni label izvori

| Izvor | Upotreba i potvrda identiteta | Ograničenje |
| --- | --- | --- |
| [Mango Alley](https://linktr.ee/themangoalley) · [zvanični Bandcamp](https://themangoalley.bandcamp.com/) | Primarni katalog: kompilacije, Augmented/Convergence miks serijali, showcase objave. Otvoreni zvanični hub i povezani katalog, uključujući MA. ADE 011 Compilation. | Datum novosti proveriti na konkretnom izdanju; pronađen katalog nije dokaz današnje najave. |
| [Sound Avenue](https://soundavenue.bandcamp.com/) | Primarni katalog: Current Moments, Retrospective, Memory Lane i druga veća izdanja. Otvoreni katalog i Current Moments Vol. 3 stranica. | Bandcamp /album/ putanja sama ne dokazuje da je izdanje album, niti da je novo. Proveriti format, datum i Suza uklapanje. |
| [Juicebox Music](https://soundcloud.com/juiceboxmusic-in) | Praveen Achary label iz Bangalorea; profil izričito potvrđuje deep progressive fokus i Juicebox Radio. | Otvoreni javni tekst prikazuje epizode iz marta 2026; ne tretirati taj indeks kao svež inventar u novembru. Audio podcast ne postaje video Recommended. |
| [One Of A Kind](https://linktr.ee/oneofakindmuzik) · [SoundCloud](https://soundcloud.com/oneofakindmuzik) | Primarni hub i profil; potvrđen label manager Jelly For The Babies. Pratiti katalog preko zvanično povezanih prodavnica i objava. | Otvoreni SoundCloud tekst prikazuje april 2026; proveriti današnje stanje preko zvaničnog huba. Veza sa progressive scenom ne opravdava rutinsku EP vest. |
| [Meanwhile Recordings](https://www.youtube.com/channel/UCuWvvMAvHyoZGY8_Rq8iwdQ) | Dopunski izvor: indeksirani opis kanala izričito ga identifikuje kao label GMJ & Matter. | Puna stranica kanala nije učitana. Status: identitet potkrepljen indeksiranim primarnim opisom, aktuelnost nepotvrđena. Ne koristiti meanwhile.bandcamp.com: otvorena stranica pripada drugom katalogu. |
| [Balkan Connection](https://www.youtube.com/channel/UC2oPmqlt9bxMoKgUvEDMQ-w) · [katalog](https://www.beatport.com/label/balkan-connection/3561) | Dopunski regionalni label izvor. Indeksirani opis label kanala potvrđuje ime i Ogi Gee Cash; katalog služi za otkrivanje izdanja. | Puni kanal nije učitan; aktuelan katalog još proveriti. Ne tvrditi da je trenutna ponuda pregledana na osnovu indeksa. |

### Stalni promoter izvor: WATT Events, 25.11.2026.

Direktna korisnička instrukcija u Suza Search chatu: „uvek proveravaj watt oni rade progresiv u holandiji”. Prema novijoj direktnoj korekciji korisnika od 27.11.2026, WATT proveravaj povremeno u rotaciji, ne u svakom terminu: „ne moras watt svaki jebeni put, ne ubacuju bas dnevno”. Pregledaj [WATT Events agendu](https://watt-events.nl/#events) i konkretne nove event stranice kada dođe na red ili se pojavi nova najava. WATT je stalni primarni organizatorski izvor za progressive događaje u Holandiji, pored medijske i label rotacije. Ako web čitač ne otvara sajt, probaj podržani browser: 25.11.2026. njime su uspešno proverene Guy J i Sasha najave, uključujući ugrađeni Weeztix ticket listing.

Proveri datum/godinu, venue/grad, lineup, lokalnu satnicu, zvanični artwork i prodajni link. Deduplikuj prema živom Calendaru i ledgeru; već objavljene događaje ne vraćaj kao nove. Potvrđenu promenu tretiraj kao dopunu postojećeg zapisa. Ovo ne menja raspored ni postojeći obuhvat ovlašćenja.

### Primena u proverama

- U svakom terminu uključi četiri korisnikova izvora: Progressive Astronaut, Klubska Scena, Grotto i Clubber. Neuspešan pristup zabeleži kao ograničenje; probaj konkretnu rubriku, ciljani site: upit ili podržani browser. Ne poistovećuj nedostupan izvor sa odsustvom vesti.
- Dodatnu rotaciju rasporedi kroz dan: ujutru Mango Alley i Sound Avenue; popodne Juicebox Music i One Of A Kind; uveče Meanwhile i Balkan Connection, uz proveru njihovih navedenih ograničenja. Mixmag Adria i DJ Mag Latinoamérica proveri u toku dana. Ovo je početna rotacija, ne ograničenje drugih relevantnih izvora niti razlog za čekanje sledećeg termina kada se pojavi važna tema.
- Za izdanja primeni najnoviji filter velikih albuma iz odeljka Prioriteti i evidencija; tuđe intervjue izostavi iz predloga za objavu. Medijske najave događaja potvrdi kod artista, organizatora, venuea ili primarnog prodavca; za Recommended potvrdi ceo dostupan video. Audio podcasti i release premijere nisu zamena za video set.
- U dnevnom izveštaju zabeleži stvarno otvorene izvore, datume, odbijene teme i nedovršene provere. Ovi primeri dokazuju relevantnost izvora; nisu novi kandidati za dnevne rezultate. Deduplikacija kroz postojeće ledgere ostaje obavezna.
- Netačni/tuđi domeni ne ulaze u rotaciju: juiceboxmusicpresents.com je LA indie/alt/rock posao, ne Praveen Achary label. SolvdMag, INSITE i drugi kandidati sa neuspelim pristupom nisu potvrđeni aktivni izvori u ovoj dopuni.

## Calendar

- Javni vodič je `https://www.progresivnasuza.com/party-guide/`. Lokalni kontekst je `website-redesign-2026/event-calendar/README.md` i aktuelni podaci/review fajlovi. README opisuje stariji prototip; sam po sebi ne dokazuje stanje javnog sajta.
- Otvori konkretan zvaničan događaj ili promoterov prodajni listing. Deduplikuj po lineupu, lokalnom datumu i lokaciji, uz normalizovana imena. Razlikuj novu najavu od ranije najavljenog, sada pronađenog budućeg događaja. Pomeranje/otkazivanje postojećeg zapisa predloži kao korekciju, ne novi događaj.
- Pripremi `title`, `start_date`, `end_date` u ISO formatu, potvrđeno lokalno početno/završno vreme i vremensku zonu ili objavljeni UTC offset, `city`, `country`, `region`, `venue`, `artists`, `source_url`, `verified_on`, `ticket_url`, `artwork_url`, izvor i poznati kredit. Nepoznato ostavi prazno uz spisak nedostataka. Proveri godinu, ponoćne prelaze i pun višednevni raspon. Instagram datum objave nije datum nastupa; naziv image fajla nije dovoljan dokaz godine.
- Prodajni link mora voditi na taj događaj i datum. Prednost ima zvaničan event artwork; za izuzetak sa fotografijom glavnog artista primeni pravilo ispod, bez nagađanja autora. Nepotpune zapise ostavi `ready_for_review` ili označi konkretan nedostatak. Potpuno proverene relevantne događaje možeš objaviti prema ovlašćenju za auto-refresh ispod; `published` zahteva dokaz javne vidljivosti.

## Recommended / Suza Recommends

Za pretvaranje novih javno dodatih setova u Instagram sadržaj primeni [pravilo za Recommended karusel i evidenciju prethodno korišćenih setova](video-karuseli-setova.md#recommended-sa-sajta-novi-karusel-posle-510-setova).

- Traži kompletne snimke nastupa, prednost daj zvaničnim artist, label, venue, festivalskim i etabliranim medijskim kanalima. Anjunadeep, Loveland, Cercle, Mixmag i DJ Mag su izvori, ne obavezna žanrovska ili kanalska kvota. Anonimni „artist vibes” miksevi nisu zamena za traženi artist set.
- Za svaki kandidat sačuvaj tačan naslov, artist/B2B sastav, direktan YouTube URL i video ID, kanal i njegov URL, datum objave, trajanje, događaj/lokaciju i datum nastupa kada su potvrđeni, thumbnail/artwork izvor i kratak konkretan razlog za Suzu. Odvoji datum upload-a od datuma nastupa; stariji nastup sa novim snimkom tako i označi.
- Deduplikuj po video ID-u i istom nastupu na drugim kanalima. Embed u članku ne znači da je set već u Recommended. Proveri aktuelni Home; lokalni `website-redesign-2026/wordpress/suza-recommends/selection.json` je pomoćni snapshot. Postoji i WP administracija `tools.php?page=suza-recommends`; njeno postojanje nije ovlašćenje za izmene.
- Potvrdi da je video dostupan ceo set, a ne pojedinačna numera, trejler ili zakazana premijera. Proveri embed kada je moguće, a pre odobrenog javnog dodavanja testiraj ga u kontekstu sajta. Ne tvrdi da je ugrađivanje provereno na osnovu watch stranice ili da je ceo set preslušan bez stvarnog preslušavanja. Player i strukturirani metapodaci mogu se razlikovati za sekundu; za pregled je prihvatljivo zaokruženo trajanje.
- „Dodaj i…” tokom sastavljanja liste proširuje aktuelni izbor; ne pretvaraj to bez konteksta u javni upis. Poštuj izričit nalog za dodavanje/objavu na sajt kada je dat. Odbijanje konkretnog seta ne postaje trajna zabrana artista, festivala ili kanala.

## Aktuelni izbor, 20. novembar 2026

Korisnik je posle početnih deset kandidata dodao solo setove Ariasa i Simona iz Metropolitana, zatim izbacio Romain Garciju, oba The Gorge kandidata i Hot Since 82. Ostalo je **osam setova**. Posle korisnikovog podsećanja na YouTube update svi su javno dodati 20.11.2026, ispred prethodnih deset, ukupno tada 18. WP readback i anonimni Home su provereni, kao i učitavanje svih osam embed plejera i thumbnailova:

| Artist / nastup | YouTube video ID |
| --- | --- |
| Quivver / Anjunadeep Malta 2026 | `vuhSHsefNnY` |
| Ewan Rill / Bruma Anniversary, Buenos Aires | `YIJBAqmczJA` |
| Kevin Di Serna / AMK Buenos Aires, warm-up za Nicka Warrena | `LRLaBtnvzBs` |
| Trilucid / Anjunakitchen | `92oSRg3KwqI` |
| Ezequiel Arias b2b Marsh / Open Air London 2026 | `jiR3Hia8-Ow` |
| Marsh / Loveland Festival 2026 | `JoF3KAyjpH0` |
| Ezequiel Arias / Metropolitano Rosario 2026 | `RxZQ9XOvSh8` |
| Simon Vuarambon / Metropolitano Rosario 2026 | `M701CkZLefY` |

Odbijeni konkretni video ID-evi: Romain Garcia `nNn4CRwcOtE`, Rezident The Gorge `coo2r7DcG-I`, James Grant & Jody Wisternoff The Gorge `H8fz3ilXBzQ` i Hot Since 82 `EqP8DLVUDMI`. Ne vraćaj ih u isti izbor kao nove predloge. Solo Metropolitano setovi su sa 27.06.2026, uploadovani u avgustu; ne predstavljaj ih kao novembarske nastupe.

Večernji izveštaji od 20.11.2026. su u tri gore navedena output direktorijuma pod `2100.md/json`. Calendar je tada javno imao 19 upcoming zapisa, a Recommended ranijih deset videa; ovo je datirani dokaz, ne trajni broj. Tri nova Calendar predloga iz Refugea i Time Warp Records vest sa artworkom pripremljeni su za pregled, bez objavljivanja. Za nastavak pročitaj stvarne izveštaje i ponovo proveri javni status.

## Automatski refresh: ovlašćenje od 20. novembra 2026

Korisnik: „da li mozemo da automatizujemo onda i refresh na homepageu tih novih evenotova i setova? mislim kada ih pronadjemo”. Postojeća automatizacija je ažurirana i ostala ACTIVE na istom rasporedu 09/15/21h. Za nove potvrđene događaje i setove koji odgovaraju Suzi više se ne traži pojedinačno odobrenje; vesti, društvene mreže, Emina tabela i poruke ljudima nisu obuhvaćeni.

Pre dopune proveri primarni izvor, relevantnost, dostupnost, duplikate i poslednja odbijanja. Za Calendar su potrebni tačna godina/datum, lineup i lokacija; satnica može ostati prazna ako nije objavljena. Za homepage kartice prednost imaju provereni zvanični artworki; kada cover nije pronađen posle istraživanja, dozvoljena je fotografija glavnog artista prema pravilu ispod. Za setove proveri kompletan video i učitavanje embeda; ne objavljuj buduće premijere. Nove setove stavi ispred postojećih, a postojeće sačuvaj. Calendar/home zadržavaju hronološki izbor najbližih događaja; kasniji novi datum ne mora odmah biti prva kartica.

Ovo ovlašćenje opisuje sadržajni auto-refresh. Za način isporuke primeni aktuelna operatorova AGENTS pravila; ako zahtevaju posebnu potvrdu za hosted upis, raniji dogovor u skillu je ne zamenjuje.

Za unos setova radi postojeći WP Tools → Suza Recommends. Calendar/Home koriste zajedničke JSON podatke u aktuelnom Suza Party Guide dodatku. Njegov admin u ovoj verziji ima publish/disable kontrole, bez potvrđenog editora događaja. Dopuni podatke i artwork kroz dostupan autorizovan način isporuke, uz svež snapshot živog stanja; ne prepisuj novije žive izmene starim lokalnim paketom. Ovaj nalog ne opravdava novu instalaciju, menjanje PHP/JS ili proširivanje pristupa samo radi unosa podataka. Ako odgovarajući pristup nije dostupan, pripremi dopunu i prijavi konkretan blokiran korak umesto tvrdnje da je osveženo. Posle upisa osveži odgovarajući page cache i potvrdi javni Home/Calendar, ID-eve, linkove, slike i plejere.

Naknadna korisnička korekcija: **David Morales / Refuge 26.11.2026.** (`morales-refuge-20261126`) i **Cristoph & Michael Anthony / Refuge 10.12.2026.** (`cristoph-refuge-20261210`) odbačeni su iz tekuće selekcije; ne vraćaj ih automatski. Patrice Bäumel & Simon Vuarambon / Refuge 27.11.2026. ostaje kandidat, uz ponovnu proveru pre eventualnog unosa. Najnoviji status u ledgeru ima prednost nad starijim dnevnim reportom ili ovim snapshotom.

### Uredničko uklapanje: naknadna korekcija, 20.11.2026.

Korisnik je rekao da **Job Jobse & Palms Trax / The Loop, Dekmantel Festival 2026** (`dkq8Q4Yn34s`) „ne pripada suzi”, kao ni **Astral Projection / Ozora Festival 2026** (`T3IfdiCnMOI`). Oba seta su uklonjena kroz WP i potvrđeno odsutna sa anonimnog Home prikaza; ostalo je 16. Automatsko istraživanje je usklađeno sa korekcijom. Ne vraćaj ih automatski i ne koristi ove ranije izbore kao pozitivan primer Suza zvuka.

Popularnost, poznato ime, zvaničan kanal ili etablirani festival nisu dovoljni za Suza preporuku. Za automatski unos traži jasnu vezu sa progressive fokusom i već prihvaćenim izborima; stilski nejasne kandidate ostavi za pregled. Ovo nije zabrana svih sadržaja Dekmantela/Ozore ili drugih artista koji se pojavljuju na tim kanalima.

### Upcoming shows: 10 događaja, 20.11.2026.

Korisnik je tražio deset stavki, poredak po datumu i automatsko osvežavanje pri unosu novih događaja. Javni homepage blok uzima prvih **10 događaja koji još traju ili tek slede**, sortirano po datumu početka rastuće; kod istog datuma naslov je stabilan drugi kriterijum. Artwork i raniji ručni prioritet ne smeju preskočiti bliži datum. Ako ima manje od deset, prikaži sve dostupne bez popunjavanja. Nema zasebnog ručnog homepage izbora: dopuna javnog Calendar feeda osvežava i ovu listu.

Izmena je 20.11.2026. objavljena u `website-redesign-2026/wordpress/suza-party-guide/assets/party-guide-home.js`, uz usklađen `dist/party-guide-home.js` da buduće pakovanje ne vrati staro ponašanje. Stranica učitava podatke bez browser cachea na otvaranju, svakih 60 sekundi dok je vidljiva i pri povratku na tab. Mrežna greška čuva poslednji uspešan prikaz. Proveren je javni blok sa deset datuma u rastućem redosledu, uključujući ranije preskočene događaje bez artworka.


### Upcoming shows: slider i izbor fotografije, 20.11.2026.

Korisnik je precizirao: deset stavki mora biti u **jednom horizontalnom slideru**, nikada poređano u više redova. Sačuvaj rastući redosled datuma i automatski izbor deset najbližih pri svakoj dopuni Calendara. Desktop ima strelice i brojač, telefon horizontalno prevlačenje; osvežavanje istih podataka ne sme vraćati slider na početak.

Za svaki prikazani događaj aktivno pronađi **stvarni cover tog događaja**. Pregledaj zvanični event/ticket sajt, objavu artista i Instagram/Facebook organizatora; zatim poster koji je organizator postavio na RA ili proverenu medijsku najavu sa identičnim datumom, venueom i lineupom. Ne stani na prvom nedostajućem OG imageu. Ako posle stvarne pretrage tih izvora ne možeš da pronađeš cover događaja, korisnik dozvoljava **fotografiju glavnog artista** kao rezervu (direktna dopuna u ovom chatu, 20.11.2026.). Koristi proverenu fotografiju tog artista iz zvaničnog artist/organizatorskog ili press izvora. U evidenciji i alt tekstu razlikuj artist fotografiju od event postera; ne predstavljaj je kao originalni cover događaja. Sačuvaj originalni URL, izvor i poznati kredit uz artwork mapu, uz vidljivi foto-kredit kada je autor poznat. **Coveri u event slideru uvek su 4:5 na desktopu i telefonu**, uključujući rezervnu fotografiju artista. Traži odgovarajući portretni original kada postoji. Ako ga nema, dozvoljen je crop (object-fit:cover), čak i kada se odseče deo postera ili teksta; korisnik je to izričito potvrdio 20.11.2026: „ako seku seku ... ako nema”. Ne menjaj odnos kartice radi čuvanja celog širokog banera i ne razvlači sliku. Ovo zamenjuje raniju instrukciju object-fit:contain i zabranu odsecanja. Ako nisu dostupni ni cover ni odgovarajuća fotografija glavnog artista, označi konkretan nedostatak za pregled; ne skrivaj raniji datum i ne tvrdi da je kartica kompletna.

Postavljeno u `party-guide-home.js`, `party-guide-home.css`, `party-guide-home-data.json` i odgovarajuće dist izvore. Dopunjeno sedam artwork zapisa, ukupno jedanaest sa sačuvanim budućim Sasha/Digweed coverom. Svih trenutnih deset događaja ima cover. Zagreb koristi poster organizatora objavljen u INSITE najavi; Belfast koristi zvanični SHINE event banner. Provereni javni desktop i 390 px mobilni prikaz, jedan red, strelice, svih deset slika, bez horizontalnog preliva cele stranice. Posle promene verzije JS/CSS isprazni Home page cache kroz postojeći WP Rocket Purge this URL i proveri anonimni Home: administratorski prikaz sam nije dokaz javnog osvežavanja.


### Calendar posteri i unos novih meseci, 21.11.2026.

Korisnik je tražio artwork i u Calendar list prikazu, a zatim pretragu svih budućih događaja, uz glavnog artista kao rezervnu sliku prema gornjem pravilu. List prikaz koristi iste ID-jeve i `party-guide-home-data.json` mapu kao Home; zajednički podaci opslužuju engleski i španski prikaz. Ne ostavljaj sliku samo u home slideru. U listi koristi kvadratni thumbnail sa `object-fit:contain`; ranije pravilo 4:5 i dozvoljenog cropa odnosi se na Home slider. Sivi logo kvadrat ostaje fallback za nedostupnu sliku.

Za dopunu postojećim mehanizmom proveri sve zavisne podatke: `party-guide-data.json` (`events` i `periods`), `party-guide-home-data.json` (artwork vezan istim event ID-jem), lokalni asset i `party-guide-locations.json` za novi grad. Meseci kojih nema u `periods` neće biti ponuđeni u filteru. Mapa traži ključ normalizovanog grada i zemlje, npr. `dhermi|albania`; koordinate potvrdi preko imenovanog geografskog izvora. Sačuvaj sve postojeće zapise iz svežeg javnog snapshota i uskladi odgovarajuće `dist` podatke da sledeći build ne poništi dopunu. Ne menjaj renderer radi običnog unosa festivala.

Zvanični poster je koristan dokaz lineupa, ali prepisuj stvarna artist imena, ne svaki fizički red teksta: **josh & sam who are twins** je jedno duo ime, potvrđeno na Anjunadeep sajtu. Razlikuj phase-one lineup od konačnog. Potvrđen prodajni URL ne dokazuje da karata trenutno ima; sold-out ili nedostupan checkout nemoj predstavljati kao potvrđenu raspoloživost.

Datirani dosije novih festivala i tačan status isporuke: [stanje 21. novembra](istorija-i-stanje.md#calendar-festivali-2027-pripremljeno-21-novembar-2026).
