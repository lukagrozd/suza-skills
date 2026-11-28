# Istorija i stanje

Projektni dosijei navedeni u ovoj referenci nisu deo paketa skillova. Potraži ih u dostupnom Suza projektu ili povezanom Drive-u; bez njih koristi samo datirani sažetak, bez tvrdnje da su dokazi ponovo pregledani.

Sažetak napravljen 1. oktobra 2026. Dopunjen 2. oktobra javnim sajtom, Instagram uzorkom, drugim kanalima i spoljnim izvorima. Ovo je datirana memorija pregledanih izvora, ne live status svih naloga ili potpuna arhiva.

Najnovije SEO stanje: [odobren nastavak za 85 članaka, trenutno nedovršen](#seo-nastavak-85-clanaka-13-novembar-2026). Ranije dopune: [Balance Croatia 2027 WordPress proba](#balance-croatia-2027-wordpress-proba-12-novembar-2026), [prvih pet uređenih website članaka i odložen nastavak arhive](#seo-i-uredjivanje-prvih-pet-clanaka-12-novembar-2026) i [pregled drugih chatova 12. novembra 2026](#pregled-drugih-chatova-12-novembra-2026).

## Website 3.0 i promotivni karusel, 13. novembar 2026

Na izričit zahtev korisnika sačuvani su [potvrđene odluke i aktuelno stanje Website 3.0](website-3-0.md): navigacija i dizajn, Read/Features, arhive i sezone, artist profili, tim, Shop/knjiga, Contact i interni upload. Najnoviji prototip je potvrđeno podignut na zaštićeni `/AI-Suza/`; glavni WordPress nije zamenjen. Izbor budućeg CMS-a ostaje otvoren. Lokalni karusel od šest slajdova i caption postoje; konačno odobrenje dizajna, Canva uvoz i Instagram objava nisu potvrđeni. Canva upload je odbijen automatskom proverom i čeka posebno odobrenje, kako piše u povezanoj referenci. Ne menjati ovim upisom nezavisan SEO status ispod.

## Balance Croatia 2027 WordPress proba, 12. novembar 2026

Izvor: ovaj chat, Clara Suess press mejl od 20. oktobra 2026, naknadni festivalski newsletter od 12. novembra i sačuvani WordPress readback/preview. Korisnik je odobrio pravljenje članka, zatim tražio prateće setove, fotografije, veće razmake i trajno potpisivanje fotografa. Na kraju je izričito tražio da se ceo postupak sačuva u skillu i potvrdio da budući izvor može biti mejl ili drugi članak na linku. Reusable pravila su u [WordPress referenci](wordpress-seo.md).

- Kreiran engleski draft, potom objavljen post **18079**, naslov **Balance Croatia 2027 reveals full lineup for Tisno return**. [Editor](https://www.progresivnasuza.com/wp-admin/post.php?post=18079&action=edit&lang=en), [preview](https://www.progresivnasuza.com/?p=18079&preview=true). Autor Luka Grozdanić, primarna kategorija Events, sekundarna News. Kreiranje novog drafta, upload slika i prvo objavljivanje potvrđeni su. [Javni članak](https://www.progresivnasuza.com/2026/11/12/balance-croatia-2027-lineup-dates-tickets/), objavljen 12. novembra 2026. u 22:35:56 CET.
- Uneti i pročitani Yoast focus keyphrase, SEO title, slug, meta description i social podaci, uz excerpt i featured artwork. Yoast SEO i readability prikazivali su Good; to nije dokaz rangiranja. Zadržana sva 97 imena iz najave.
- Dodati zvanični 2026 aftermovie, Hernán Cattaneo set iz 2025. i Dmitry Molosh set iz 2026, kao responzivni YouTube playeri uz odgovarajuće delove priče. Previewi su učitani; reprodukcija aftermovie-a potvrđena u članku i zatim pauzirana. Dodati relevantni interni i zvanični linkovi.
- Iz press foldera sa fotografijama iz **2026**, povezanog u mejlu, dodata dva kadra Mili Villamil: waterfront i noćna publika. Originali 6000×4000, web kopije 1600×1066; vidljiv kredit u oba captiona, opisni alt tekst. Media ID-evi: cover 18080, fotografije 18084 i 18086.
- Posle korisničke korekcije svih pet media figura dobilo je vertikalnu marginu 48px, a captioni 12px razmaka od materijala. Sačuvani HTML pročitan i upoređen; desktop i mobilni prikaz na 390px provereni bez horizontalnog prelivanja. Privremeni viewport resetovan.
- Korisnik je potom pitao da li možemo da publishujemo. Pokušaj objave odbijen je automatskom proverom pre izvršenja jer aktuelna dostupnost karata nije potvrđena kroz nedostupan prodajni red čekanja. Posle odbijanja ponovo je potvrđen status **Draft**. Zatraženo je izričito prihvatanje tog ograničenja. Korisnik je kasnije, posle ponovnog objašnjenja, rekao „objavljuj”. Novi pokušaj je uspeo: WordPress je prikazao Post published i status Published. Ranija blokada je istorijski događaj, ne trenutni status posta.
- Datirani navod o manje od 100 karata ostao je jasno pripisan newsletteru od 12. novembra. Nije potvrđeno checkout stanje. Authenticated draft preview imao je canonical `?p=18079` i neispravan draft `datePublished` u postojećoj NewsArticle schemi; posle uspešne objave potvrđeni su ispravan javni self canonical i `datePublished: 2026-11-12T21:35:56+00:00`, uz SEO title/description, jedan H1 i index/follow. Mobilni javni prikaz na 390px nema horizontalno prelivanje. Globalne SEO postavke nisu menjane. Postojeći Imagify panel pokazivao je Invalid API key; nije popravljan.

Lokalni dosije: `{SUZA_PROJECT_ROOT}/output/balance-croatia-2027/`. `wordpress-content.html` je sačuvani HTML sa završnim razmacima, `article.md` čitljiva verzija, `seo.json` metapodaci/provere, `sources.md` izvori, a `photos/` originali i web kopije. Prikazi završnog drafta su `preview-spacing-desktop.jpg` i `preview-spacing-mobile.jpg`; dokaz objave je u `published-desktop.jpg` i `published-mobile.jpg`. Ovo je dokaz konkretne probe, ne univerzalni template sa obaveznim brojem materijala.

## SEO nastavak 85 clanaka, 13. novembar 2026

Korisnik je odobrio narednih 35, zatim još najmanje 50 članaka. Za ovu grupu izričito preskočiti **Elevation Series, Progressive Tales i Suza Records release objave**. Dopuniti i urediti tekst gde je potrebno, uz proverene informacije. Ovo nije trajna zabrana rada na tim serijalima u zasebno odobrenom zadatku.

**Rad nije završen.** Pripremljeno je svih 85 paketa u dosijeu `{SUZA_PROJECT_ROOT}/seo/narednih-85-2026-11-13/`. `plan-final.json` je aktuelan kompletan plan; `backup.json` čuva originale; `results.json` sadrži **11 potvrđeno sačuvanih** postova iz konačnog obuhvata. Javna završna i mobilna provera još nisu završene. Detaljan status, izvori i sledeći koraci nalaze se u `STATUS.md` u istom dosijeu.

Pre nego što je korisnik isključio Suza releases, sačuvano je i 8 release postova: 17736, 17732, 17728, 17724, 17720, 17714, 17184, 16907. Oni su odvojeni od cilja od 85 i nisu vraćani. Posle isključenja ne nastavljati release postove; EANP 16878 nije potvrđeno sačuvan.

Lista sajta se menjala tokom rada: više ranije izabranih stream/Rove objava nestalo je iz objavljene arhive, a editor je za neke prevode prijavio korpu. Nisu vraćani ili brisani; zamenjeni su narednim dostupnim člancima. Osveženi izbor od 85 završava se sa **N-tchbl, ID 7210**; kandidat nakon njega je **Amonita – When We Dip Radio #167, ID 7113**, uz novu proveru liste pri nastavku.

Čuvanje sledećeg članka **16852, Guy J Live @ Rachos Volcano, Romania 25-06-2022**, zaustavljeno je na confirm dijalogu. Unete vrednosti prethodno su upoređene sa planom, ali čuvanje nije potvrđeno. Mac je zaključan i automatsko otključavanje nije uspelo; automatska provera je odbila prihvatanje dijaloga dok pouzdana provera editora nije moguća. Korisnik je zamoljen da otključa računar i potvrdi nastavak. Ne zaobilaziti blokadu; posle otključavanja prvo proveriti dijalog, stvarne vrednosti i eventualno već sačuvano stanje.

Google Search Central ponovo je proveren 13. novembra, uključujući dokumentacione izmene, people-first sadržaj, title links i snippets; poslednja izmena 12. novembra odnosi se na Referer analitiku. Search Console nije pregledan. Za najave jasno čuvati istorijski kontekst i ukloniti zastarele aktivne ticket/transport pozive; za tuđi preneti tekst navesti stvarnog autora i primarni izvor. U pripremi su očuvani originalni intervju odgovori/pitanja, slike, iframe izvori i galerijski image ID-evi. Ne proglašavati pripremu objavom.

## SEO i uredjivanje narednih deset clanaka, 13. novembar 2026

Korisnik je u ovom chatu izričito nastavio rad: „mozes da krenes sa narednih 10 clanaka da sredjujes SEO i sve ostalo kako smo se dogovorili”. To je odobrenje za ovu grupu postojećih objava; nije odobrenje za celu preostalu arhivu.

Potvrđeno ažurirano i javno provereno svih deset: **17931 Flows Festival 2026**, **17909 Deep Dish GU49 Dublin**, **17888 ULF podcast**, **17855 Danny Bonnici intervju**, **17866 Guy J GU48 Córdoba**, **17844 Jamie Stevens & Danny Bonnici Pretty But Lost**, **17820 Balance Croatia 2026 line-up**, **17797 ADE 2025**, **17778 Balance Croatia 2026 return announcement** i **17770 Sound of a Dream / Lee Burridge**. Novi postovi nastali u drugim sesijama nisu ponovo obrađivani umesto ovih deset.

- Upisani i ponovo pročitani prilagođeni Yoast title/description/keyphrase i sažeci za prazne excerpte, uz preciznije uvode, H2/H3 i relevantne interne/primarne linkove. Postojeći dobar Lee meta opis i ključni pojam sačuvani su. Stari ticket/preorder CTA-jevi uklonjeni ili jasno istorijski označeni.
- Svih 27 originalnih slika u telima članaka ima alt prema vizuelnom pregledu. Ceci Minassian vidljivo kreditovana punim imenom. Svi originalni iframe/video/Instagram izvori sačuvani; pitanja i odgovori Danny intervjua ostali su doslovno isti. ULF ime i njegov tag ispravljeni u Blake Jarrell bez globalnog preimenovanja stare taksonomije.
- Sačuvani URL/slug, autor, originalni datum, jezik i jezičke veze. Javno potvrđeni SEO title/description, self canonical, index/follow i po jedna postojeća NewsArticle schema. Desktop i mobilni 390 × 844 px pregled završeni; svi mobilni scrollWidth/clientWidth 390/390, bez sadržaja van ekrana. Privremeni device prikaz isključen.
- U ovoj temi FitVids ispravno izračunava YouTube 16:9 iz numeričkih atributa 560 × 315. Početna zamena width atributa sa „100%” izazvala je pogrešnih 315% vertikalnog prostora; oba pogođena članka su ispravljena i konačno potvrđena na 56,25%. To je nalaz ove konfiguracije, ne nalog za globalni CSS ili plugin izmenu.
- Google Search Central dokumentacija proverena ponovo 13. novembra pre grupe. Search Console, novo indeksiranje, pozicije i rast poseta nisu mereni. Učitavanje i raspored playera potvrđeni su; kompletna reprodukcija svakog zapisa nije testirana.

Dosije: `{SUZA_PROJECT_ROOT}/seo/narednih-10-2026-11-13/`. Završni izveštaj (projektni dosije: `seo/narednih-10-2026-11-13/izvestaj.md`) daje svih deset javnih linkova. `backup.json`, `plan.json`, `results.json`, `public-final.json` i `qa.json` čuvaju original, završne verzije i dokaze; `izvori.md` čuva research log. Snimci `1-desktop.png` do `10-desktop.png`, `1-mobile.png` do `10-mobile.png` i `trailer-mobile.png` dokumentuju prikaz.

**Mesto nastavka:** sledeći kandidat u pregledanom engleskom redosledu je **82 I Elevation Series with At Dawn, ID 17763**. Ovih deset su završeni. Ne nastavljati ostatak bez novog zahteva; pri nastavku ponovo proveriti redosled i stanje.

## SEO i uredjivanje prvih pet clanaka, 12. novembar 2026

Izvor: ovaj chat o SEO-u sajta, direktna odobrenja i lokalni readback izveštaji. Korisnik je odobrio prvih pet postova, zatim preuređivanje članaka gde treba, pa konkretne pripremljene izmene sadržaja i dva naslova porukom „da, izmeni”. Posle prvog SEO prolaza rekao je „odlicno”. Ovo su odobrene i potvrđeno primenjene izmene; nema nove provere živog sajta pri ovom upisu u skill.

### Završeni postovi

Redosled je bio pet najnovijih objavljenih postova u tadašnjem engleskom prikazu, ne pet intervjua i ne pet postova kroz sve jezike.

| ID | Članak posle izmene | Potvrđena promena sadržaja |
| --- | --- | --- |
| 18057 | [D-Nox: Create moments that stick to your mind](https://www.progresivnasuza.com/2026/10/12/d-nox-interview/) | Kraći uvod, DAB iz decembra 2024, četiri H2 i interni link ka Balance kompilaciji. Pitanja i odgovori ostali doslovno isti. |
| 18048 | [Big Bells x Audiosolo ADE 2026](https://www.progresivnasuza.com/2026/09/13/big-bells-x-audiosolo-ade-2026/) | Jasniji uvod, tri H2, pregledna prvobitna postava i provereni datum/vreme/lokacija, arhivski kontekst i event linkovi. Sačuvane originalne B2B najave uz napomenu da kasniji izvori mogu imati razlike. |
| 18036 | [This Is Balance Croatia 2026: 33 Exclusive Tracks](https://www.progresivnasuza.com/2026/07/20/balance-croatia-count-down-to-award-winning-festival-with-album-of-33-exclusive-tracks-from-artists-appearing/) | Novi kraći H1, povod u uvodu, dva H2, provereni primeri iz trackliste i interni/zvanični linkovi. |
| 18025 | [Moby at Kalemegdan: Belgrade Concert Announcement for 21 July 2026](https://www.progresivnasuza.com/2026/07/03/the-great-live-spectacle-moby-on-july-21st-at-kalemegdan/) | Novi H1, kraći uvod, tri H2 i pregledne event informacije. Arhivska najava umesto aktivnog ticket CTA; očuvan foto kredit oscvisual. |
| 17950 | [005 I Progressive Diary with Nick Warren](https://www.progresivnasuza.com/2026/05/16/005-i-progressive-diary-with-nick-warren/) | Blago preuređen kratak uvod, očuvan video i interni link ka članku o albumu Turbulence; bez veštačkog produžavanja. |

Za svih pet sačuvani su prilagođeni Yoast SEO naslovi, meta opisi i fokusne fraze. Četiri prazna meta opisa popunjena su, a postojeći D-Nox opis doteran. Posle uređivanja tela pročitana je sačuvana verzija i provereno da SEO polja, canonical i index/follow oznake ostaju ispravni. URL-ovi, autori, jezici, datumi objave, fotografije i iframe adrese ostali su sačuvani. Pregledani su desktop prikaz i mobilna širina 390 px, bez horizontalnog prelivanja.

Granice dokaza: provere su urađene u prijavljenoj browser sesiji. Embedovi su prisutni; kompletna reprodukcija svakog snimka nije testirana. Nisu mereni ponovno Google indeksiranje, pozicije, impresije, klikovi ili rast poseta. Search Console nije pregledan niti podešen. Ovo nije audit cele arhive ili globalnih SEO postavki.

### Dosije i preostali nalaz

Lokalni dosije: `{SUZA_PROJECT_ROOT}/seo/`.

- Prvi SEO prolaz (projektni dosije: `seo/prvih-5-izvestaj-2026-11-12.md`): tačna SEO polja i stanje pre njihovog upisa. To je istorijska faza; kasnija izmena tela ima prednost nad tadašnjom beleškom „nisu rađene izmene podnaslova”.
- Završni izveštaj uređivanja (projektni dosije: `seo/clanci-prvih-5/izvestaj-objavljeno.md`) i odobrene verzije (projektni dosije: `seo/clanci-prvih-5/pregled-izmena.md`).
- `seo/clanci-prvih-5/backup-pre-uredjivanja.json`: originalni sadržaj; `plan-uredjivanja.json`: plan; `rezultati.json`: sačuvane verzije, javni readback i provere. Fotografije prikaza `1-objavljeno.jpg` do `5-objavljeno.jpg` i `mobilni-pregled.jpg` su u istom folderu.
- Postojeći Balance SoundCloud player pokazao je 35 stavki, dok zvanična festivalska tracklista navodi 33 trake kompilacije. Tekst prati zvaničnu objavu, a postojeći player je očuvan. Ne menjati broj na osnovu playera bez nove provere izvora.

### Trajno pravilo i mesto nastavka

Korisnik je naložio da se uvek prate najnovije Google smernice. Pravilo je sačuvano jednom u [WordPress SEO referenci](wordpress-seo.md#trajno-korisničko-pravilo-aktuelne-google-smernice); primenjuje se na buduće članke i svaki odobreni nastavak arhive.

Odluka na kraju rada 12. novembra 2026: „za sada necemo raditi sve. mozda kasnije”. Naknadni nastavak je zabeležen u [grupi od deset od 13. novembra](#seo-i-uredjivanje-narednih-deset-clanaka-13-novembar-2026). Završeno je ovih pet; ostatak nije odobren za automatski nastavak. Sledeći kandidat u tadašnjem engleskom redosledu je **Flows Festival 2026 by Sinergia, ID 17931**. Pri novom zahtevu proveri aktuelni redosled i stanje, pa nastavi bez ponavljanja završenih postova.

Tadašnji brojači administracije: 1.352 objavljena posta ukupno i 684 stavke u engleskom prikazu; jezičke verzije nisu broj jedinstvenih članaka. Predlog narednih 20 i okvirne procene vremena bili su asistentovi predlozi, ne odobrena nova grupa ili garantovani rok.

## Javna dopuna 2. oktobra 2026.

Pročitani Our Story, kontakt i kategorije, šest različitih članaka i pet Instagram captiona. Izvori i razlike u tonu nalaze se u [sajt i Instagram](sajt-i-instagram.md). Javno su potvrđene Yuco najava od 28. septembra i Season Nine / Extended najava od 25. septembra. Ovo dopunjava prethodnu memoriju u kojoj ti nacrti nisu imali dokaz objave.

Nije vršena nova provera Studija, SoundSystema, mail slanja ili dogovora sa promo kanalima. Javna Yuco welcome objava nije premijera trake, prodajni link ili dokaz poslatog promo upita.

Naknadno u istoj sesiji pregledani Linktree, YouTube kanal/Diary playlista i puni opis 008, SoundCloud javni tekst, Apple feed opisi, Bandcamp početni katalog, Beatport istaknuta label stranica i javni Facebook deo sa Party Guide captionom. Pročitani/indeksirani i relevantni tekstovi Only Clubbing, Big Bells Digital, Urbanbug, Nova.rs, Klubskascena.hr, primarni izdavač Infinity Lighthouse, fondacijska lista Podrži život i artist stranica Balance Croatia. Tačan obim, datumi, linkovi i nedostupni sadržaj u [proširenoj javnoj referenci](kanali-i-spoljni-izvori.md). Facebook grupa nije pročitana, audio/video nije preslušan.

Direktan novi brief za Tales 281 sada je D-Nox i Hobin Rude, umesto ranijeg John 00 Fleminga. Žurka u Ben Akibi sa Danny Howells, Pookie i Aćim i zahtev za više artist konteksta sačuvani su u [aktuelnim briefovima](aktuelni-briefovi.md). Skill je dopunjen; Studio raspored nije menjan. Korisnik je pitao o mogućnosti deljenja sa timom, pa izričito rekao da ne pravimo paket; paket nije napravljen ili deljen.

## Pregledani razgovori

| Tačan naslov | ID | Doprinos |
| --- | --- | --- |
| Suza Automate | 01a0c89f-ae18-7230-ab83-e68e58e17627 | Ranije prikazan kao Automate. Sve tada dostupne stranice turn sažetaka: organizacija, originalni 279 primer, epizoda 281, Studio, footer, trackliste, Records i Rewrite Desk. |
| Rewrite Promo Copy | 6aba2f64-2504-83eb-9177-4b51c8c70a0f | Yuco brief i odbacivanje generičkog hype-a. |
| Najava nove sezone Tales | 6ab64611-3584-83ed-a757-d2eda7a3aecc | Season Nine, October 10, Extended nacrt, host miksevi, platforme. |
| Smisli naziv za podcast specijal | 01a0d7f6-f980-7472-b8b7-4f8d64c1a3e7 | Najnovija stranica sa naming razmenom: Selected pravac, bez konačnog izbora. Nepovezani lični/radni podaci izostavljeni. |
| Predloži drugi naslov | 01a0df7e-f408-7ba3-bc0f-b62949571aea | ADE naslovi i korisnikov izbor Party Guide. |
| Suza Records Bot | 01a0f755-58f5-7de0-ba2a-52a3be6f44e6 | Ranije prikazan kao Planiraj promociju SUZA038. Pilot promocije Yuco izdanja i lokalni dosijei. |

Za precizan dokaz koristi read_thread sa ID-em. Izvorna korisnička poruka ima prednost nad sažetkom. Ne šalji poruke drugim chatovima radi dopune bez korisničkog naloga.

## Pregled drugih chatova 12. novembra 2026

Na korisnikov zahtev da se izvuku nova Suza saznanja iz drugih chatova pregledana je lista aktivnih i arhiviranih Codex i ChatGPT razgovora. U Codex istoriji pregledane su obe vraćene stranice; u ChatGPT istoriji najnovija stranica sa 50 razgovora, koja doseže do septembra. Nije pretražena cela starija ChatGPT arhiva. Izbor za čitanje napravljen je po Suza temama, a ne samo po projektu: nekoliko razgovora o Suzi nalazi se pod drugim projektnim folderom.

Tabela ispod čuva izvore za sadržaj zadržan u skill-u. Korisničke poruke i odgovori pročitani su preko `read_thread`. „Cela dostupna istorija” znači da alat u tom čitanju nije ponudio sledeću stranicu, ne da su svi originalni prilozi i raniji podaci nužno izloženi. Slike i audio/video prilozi iz starih chatova nisu pregledani ili preslušani. Novije javno stanje i hosted aplikacije nisu proveravani tokom ove dopune.

| Tačan naslov pri pregledu | ID | Obuhvat i rezultat |
| --- | --- | --- |
| Najavi Progressive Tales 282 | 01a1cbd1-5237-7a32-af87-caac2f6366b1 | Cela dostupna istorija. Odobren primer već sačuvan drugim chatom; dopunjen brief i povezani izvori. |
| Napiši najavu za Nicolasa Rada | 01a1c5c3-bb22-7ff3-bf14-897b264a4556 | Cela dostupna istorija. Tema albuma prva, čist copy, engleski titlovi i plan premijere. Nepovezani radni rewrite izostavljen. |
| Analiziraj kanal i napiši skripte | 01a1c9a2-fb99-7bb0-a871-9a6b24527309 | Cela dostupna istorija i lokalni Involver brief. 9:16, dinamika, Monument Extended, logo, pouka; v2 je test. |
| Pregledaj Suza Records 035–050 | 01a1c1a5-0ae0-7f33-88fa-5f829a08685f | Cela dostupna istorija. Figma fajl, formati i nedovršen status; označena razlika u redosledu naslova 039. Nepovezani dnevni zapis izostavljen. |
| Napiši uvodni script za epizodu 281 | 01a11574-3c59-7dd3-94d2-f010e9a0d7ff | Obe stranice dostupne istorije. Kratak audio intro, uloge, mesečni extended format, urednički ton i Rude Resonance. |
| Napiši YouTube opis za Yuco EP | 01a16cef-9001-70f1-83ed-8b4a7af202e6 | Cela dostupna istorija. Nacrt opisa i tadašnji Beatport URL, bez potvrde objave. |
| D-Nox intervju: finalni materijal | 01a12074-8b97-7482-8f89-b59aee8b5c22 | Vraćen završni asistentov materijal: intervju, SEO i carousel. Nije vraćena nova korisnička potvrda; naslov chata nije dokaz odobrenja ili objave. Postojeće pravilo pratećih linkova već sačuvano. |
| Napravi portfolio od ovoga | 01a1bc4e-0cac-70a3-8aaa-125ab2a42864 | Poslednja dva turna, posle read-size greške sa deset. Lični portfolio i dark/Apple pravac nisu preneti u javni Suza identitet. Starije stranice nisu čitane. |
| Napiši Henriju mejl za mastere | 01a18c08-eda2-7823-bf30-5aadaa54e666 | Cela dostupna istorija. Neposredna formulacija za mastering, samo nacrt. |
| Instagram objave za knjigu | 6af5834f-63bc-83ed-aa3c-330da6816081 | Cela dostupna tekstualna istorija. Druga godina na Infinity Lighthouse štandu, online shop i autentična korica. Prilozi nisu vizuelno provereni. |
| Predlog servisa za Suzu | 6af3b5cd-62b8-83eb-b4f4-224be33e0e8a | Cela dostupna tekstualna istorija. Korisnik izričito traži zaseban tool/servis/app, a ne rad za Suzu; predlozi nisu preneti kao Suza planovi. |
| Instagram caption writing | 6aea0f8a-1ca8-83eb-acd2-22fffa991b09 | Cela dostupna tekstualna istorija. Yuco preview, jasniji Beatport CTA i ispravka imena, 3. novembar. |
| Instagram caption writing | 6ad724e2-f9a0-83ed-8c19-22119721bd84 | Cela dostupna tekstualna istorija. Festivalski caption, prirodno uzbuđenje i konkretna pitanja o favoritima, 20. oktobar. Nije potvrđena objava. |
| Sređivanje opisa sezone | 6aca37d5-0e9c-83eb-b2c3-598e53c67aac | Cela dostupna tekstualna istorija. Izričito traženo pamćenje stila platformskih opisa; sačuvani kratki izvodi, bez dupliranja tracklista. |
| Promo rates for Progresivna Suza | 6ac72eb2-1fcc-83ed-809d-7b5e51074875 | Cela dostupna tekstualna istorija. Okvirni cenovnik ostaje predlog, bez tretiranja istorijske statistike kao sadašnjeg reach-a. |
| Naplaćivanje promo mikseva | 6aca935f-77ec-83ed-8641-2a06821528d7 | Cela dostupna tekstualna istorija. Istraživačko pitanje, bez odluke o naplati gostovanja. |
| Suza Skill | 01a12068-715a-7b43-9a84-a0a9ac2d8d72 | Poslednjih deset turnova. Prethodno odobreni PT281 tracklist captioni i organizacija već su u skill-u; predlozi daljih modula nisu proglašeni novim zahtevima. |
| Suza Skill | 01a0f956-22a4-7c00-b700-0d8843d13f27 | Poslednjih deset turnova. Sačuvana korekcija da je preview konkretno Holding Moments; poetski nacrt nije prihvaćen primer. |
| Suza Automate | 01a0c89f-ae18-7230-ab83-e68e58e17627 | Poslednjih deset turnova. Nema novog dokaza da API, timska baza ili Studio email slanje rade; prethodni datirani status ostaje. |
| Pošalji nove tracke na promo listu | 01a1c657-139e-7362-a433-6ce35b6944bd | Poslednjih deset turnova. Slanje 112 mejlova i korisnikove korekcije već su sačuvani; kampanja nije ponavljana. |
| Suza Records Bot | 01a0f755-58f5-7de0-ba2a-52a3be6f44e6 | Cela dostupna istorija. SUZA038 pilot već sačuvan; nije utvrđeno novo slanje ili booking premijere. |
| Napiši 3 prompta za Nano Banana | 01a15574-c81f-7f72-a03f-4faf16c200f0 | Cela dostupna istorija. Sačuvan konkretan ADE/Veronica intervju set brief, odvojen od stvarne realizacije. |

Nove trajne smernice nalaze se u [tonu](ton-i-primeri.md#dopune-iz-drugih-chatova-12-novembar-2026), [Tales formatima](progressive-tales.md#platformsko-pakovanje-i-audio-uvod), [intervju najavama](intervjui-i-rewrite.md#instagram-i-youtube-najava-razgovora), [Records pravilima](suza-records.md#najave-izdanja) i [vizuelnoj referenci](vizuelni-identitet-i-video.md). Datume i operativne podatke čuvaju [briefovi](aktuelni-briefovi.md), a komercijalne ideje su označene kao [predlozi](radni-formati.md#promo-cenovnik-kao-radni-predlog).

## Suza Studio: poslednje zabeleženo

Adresa: https://suza-studio.luka-grozd.chatgpt.site/

Asistent je prijavio objavljenu privatnu aplikaciju: čuvanje/uređivanje, kopiranje, CSV export; Rewrite Desk, Podcast i Records; Records → Promo List i personalizovan email preview. Dark/glass izgled, engleski UI, Completed odvojeno od Published. Projects, Calendar i Finance neaktivni. Skill nije ponovo testirao te funkcije.

Preostalo u poslednjem dostupnom stanju:

- AI generisanje nije povezano; kreiranje API ključa odbijeno. Test potrošnje za 281 nije izvršen. Generate dugme nije dokaz da API radi.
- Email slanje nije povezano.
- Tim od četvoro je željeni budući rad. Dodavanje ljudi odloženo do završetka funkcionalnosti; zajednička baza nije potvrđena kao završena.
- Newsletter iz vesti, izdanja i podcasta je ideja, ne aktivan modul.
- Direktna Google Sheets sinhronizacija nije potvrđena; CSV export je zasebna stvar.
- Canva raspored teksta je pripreman; automatsko popunjavanje iz aplikacije nije potvrđeno.
- Prijavljena je 71 jedinstvena promo adresa, bez ponovnog prebrojavanja tokom pravljenja skill-a. Adrese primaoca nisu prenete u globalni skill.

Pre tvrdnje „radi” pregledaj stvarni kod/UI i relevantnu funkciju. Korisnik ne želi plan predstavljen kao gotov proizvod. Studio dizajn preference nisu kompletna javna brand pravila.

## SUZA038 dosije

Folder: {SUZA_PROJECT_ROOT}

| Fajl | Svrha |
| --- | --- |
| SUZA038-pilot-plan.md | Plan, izvori, metapodaci, predloženi termini i merenje. |
| SUZA038-poruke.md | M01–M09 nacrti, nisu poslati/objavljeni. |
| SUZA038-kontakti.md | Kontakti, statusi, stvarni dogovori i događaji. |
| SUZA038-Yuco-bio.md | Bio, izvori i granice tvrdnji; Yuco nije YokoO. |

Na drugom računaru fajlovi možda nisu dostupni; koristi datirani sažetak i traži dosije samo za detalje potrebne zadatku.

Stanje na 1. oktobar 2026:

- Artist **Yuco** prema korisničkoj potvrdi; ne menjaj metapodatke u DJ YUCO ili YokoO.
- Last Sunrise EP, Suza Records, SUZA038, izlazak 23. oktobra 2026, Proton distribucija.
- Last Sunrise (Original Mix), Holding Moments (Original Mix), Laced Melodies (Original Mix), tim redom.
- Javni release link: https://go.protonradio.com/r/rljJt0YxAqjfc
- Proton stranica: https://protonradio.com/releases/323215/last-sunrise
- Cilj: stvarna Beatport prodaja; promo budžet 0 za premijere, repostove i uredničku podršku. Ovo je pravilo pilota, ne trajna zabrana plaćene promocije za svaki projekat.
- Kandidati: Proton i Progressive Astronaut, zatim When We Dip; PHA/Sweet Space rezerve; Change Underground za urednički ugao. Nijedan nije potvrdio besplatan termin.
- Predloženo: Last Sunrise premijera 16. oktobra, Holding Moments 20. oktobra, Laced Melodies release-day 23. oktobra. Nisu rezervisani termini.
- Beatport preorder nije dostupan u poslednjem dosijeu; Proton prikazuje Coming Soon. Proveriti pre CTA-ja.
- Press Date, stvarni preorder datum, ekskluzivnost i prodajna baza nisu očitani iz SoundSystema. WAV/artwork paket i primarni Yuco profil za tagovanje čekaju dopunu.
- Audio EP-a nije procenjen; ne izmišljaj opise traka.
- Istraživanje i lokalna priprema urađeni; nijedan kanal nije kontaktiran u poslednjoj evidenciji. Za nastavak proveri dnevnik i aktuelno ovlašćenje.

Naknadni nalaz: zasebna javna Yuco welcome objava već postoji od 28. septembra 2026, pročitana 2. oktobra. Izjava da M01–M09 iz lokalnog dosijea nisu poslati/objavljeni odnosi se na te konkretne nacrte; ne tvrdi da nijedna SUZA038 društvena najava ne postoji. Datum izlaska i stanje kupovine nisu potvrđeni tom welcome objavom.

Privatni preview je u lokalnom dosijeu, ne u javnom copy-ju ili univerzalnom footeru. Za konkretan pitch pročitaj odgovarajući fajl.

Potvrđena podrška zahteva traku, format/platformu, datum/vreme sa zonom, naknadu 0 i embargo. „Sounds good” je interesovanje. Ne obećavaj istu ekskluzivnu premijeru dvema stranama. Kontakti/uslovi su datirani; proveri aktuelnost kada zadatak zavisi od nje. Stvarni Press Date ima prednost nad planskom procenom. Klik, stream i repost nisu Beatport prodaja.

## SUZA039 promo slanje

Stanje kampanje 10. novembra 2026, uneto u skill 11. novembra na korisnikov zahtev. Izvor: ovaj razgovor i lokalna evidencija sa Gmail readback proverom. Ovo ne ažurira status Suza Studio aplikacije: slanje je izvršeno kroz povezani Gmail u ovom chatu.

- Izdanje: **[SUZA039] Audiologs - The Sun & The Moon**, tada upcoming release. Tracklista je proverena u korisnikovoj privatnoj SoundCloud plejlisti: The Moon (Original Mix), The Sun (Original Mix), The Sun (Sound Fusion Remix), tim redom. Datum izlaska nije bio utvrđen pri slanju 10. novembra; korisnik je 12. novembra zadao preorder 17. i izlazak 29. novembra. [Noviji brief, bio i status najave](aktuelni-briefovi.md#suza039-audiologs---the-sun--the-moon).
- Pošiljalac **progresivnasuza@gmail.com**, potvrđen Gmail profil. Pre kampanje poslata su dva odvojeno odobrena testa; testovi nisu deo broja 112.
- Početnih 73 reda: uklonjena dva identična duplikata (Bodai, Simos Tagias) i Luka Milcic, pa ostalo 70 jedinstvenih adresa. DJ Ruby potvrđen kao `djruby@me.com`; u Sheetu ispravljen i pogrešni mailto link. Dve različite Henry Saiz adrese zadržane. Lukai na drugoj adresi ostao je na listi. Ove izmene opisuju ovu kampanju, nisu neograničeno pravilo isključivanja artista.
- Dodata 42 kontakta sa izvorima. Na korisnikov zahtev uklonjeno 45 istraživačkih kandidata bez potvrđene promo adrese; njihov spisak se ne čuva u skill-u.
- Canonical tab **Promo List** ažuriran i proveren na **112 jedinstvenih adresa**, u `A3:C114`, sa imenima za obraćanje. Za 42 nova kontakta izvori i vrsta kontakta upisani su u beleške email ćelija. Link i šema liste su u [promo pravilima](suza-records.md#promo-email).
- Posle korisnikovog „salji”, svih **112 mejlova poslato je pojedinačno** 10. novembra 2026, između **18:17:48 i 18:26:15 CET**. Za svaki su pročitani Gmail primalac, pošiljalac, konačni HTML tekst i SENT status; 112 jedinstvenih Gmail message ID-eva. Pri završnoj proveri nije bilo uočenih povratnih grešaka. To nije dokaz konačne isporuke, čitanja ili DJ podrške; naknadne odgovore i bounce-ove proveri uživo kada se zatraže.

Dosije: `{SUZA_PROJECT_ROOT}`.

| Fajl | Uloga |
| --- | --- |
| SUZA039-slanje-2026-11-10.json | Konačan odobren tekst, snapshot 112 primalaca, statusi sent, vremena i Gmail message ID-evi. Ovo je dokaz izvršenog slanja. |
| SUZA039-slanje-2026-11-10.jsonl | Evidencija pokušaja, pojedinačnih potvrda i završne provere. |
| SUZA039-novi-promo-kandidati.json / .md | 42 istražena nova kontakta, obraćanja i izvori. |
| SUZA039-promo-mailovi.json / .md | Raniji lokalni nacrti za početnih 70; mogu sadržati tekst pre završnih korekcija. Ne koristiti ih kao status slanja ili konačan copy. |

Na drugom računaru lokalni dosije može nedostajati. Tada koristi ovu datiranu evidenciju i aktuelni Sheet/Gmail; ne izmišljaj pojedinačne ID-eve i ne ponavljaj već poslatu kampanju samo zbog nedostupnog lokalnog fajla. Adrese primalaca ostaju u listi i dosijeu, ne kopiraju se sve u globalni skill.

## Sony MDR-3R i Marsh Home, 16. novembar 2026.

Na korisnikov zahtev pripremljena dva nova engleska NEWS karusela sa više teksta, captionima i dodatnim istraživanjem zvaničnih sajtova i društvenih objava. Pre izrade pregledane su poslednje sačuvane Canva dorade GU `DAHa0Syp0Kg` (12 strana), Quattro `DAHa0ZOpLVE` (9) i Daft Punk `DAHa0TIsMOw` (5), bez menjanja tih dizajna. To su datirani pregledi, ne garantovan budući broj strana.

- **Sony MDR-3R:** [aktuelna Canva](https://www.canva.com/d/qovEwAx6Ij2IKZF), ID `DAHbFOb87Uo`, isporučeno 7 strana. HQ originali sa Sony Scene7; inicijalni 400 px press thumbnaili isključeni iz produkcijskog paketa. EU launch cene razlikovane od lokalnih cena/stocka, a Sony tvrdnje o tuningu od listening review-a. Izvorni OnlyClubbing URL nije bio potpuno dostupan, pa su činjenice proverene na primarnim Sony stranicama.
- **Marsh Home:** [aktuelna Canva v2](https://www.canva.com/d/VGhhp6EN1RlN-3T), ID `DAHbFIcZjCg`, isporučeno 9 strana, uključujući kompletnu tracklistu. Prvi import `DAHbFCEzOsE` je prevaziđen zbog pokvarene trackliste; ne nastavljati u njemu. Dan Medhurst potvrđen iz EXIF-a originalnih zvaničnih portreta; garden fotografijama iz zvanične Instagram objave ne pripisivati tog autora bez dokaza. Vinyl prikaz je označen kao official product mockup.
- **Urednički ugao Marsha:** korisnik je izabrao aktuelni profil i album Home, uz osvrt na Beograd. Stari datum 24. oktobar 2026. nije važeći: tokom istraživanja BLNDR je potvrdio 26. februar 2027, Hangar Stage 3, Luka Beograd, 23:00, sa Amonitom. Pre buduće objave ponovo proveriti aktuelni event status, ne prenositi ovaj datum bez vremenskog konteksta.
- Oba karusela izvezena kao zasebni native Canva PNG-ovi 1080 × 1350, sa captionima, linkovima i HQ paketom. **Korisnik zatim najavljuje ručne Canva dorade.** Ne prepisivati ih lokalnim HTML-om, ne smatrati stare ZIP-ove finalnim i ne tvrditi da su novi dizajni konačno prihvaćeni. Pri sledećem radu učitati aktuelnu Canvu; pravilo je u referenci uredničkih karusela. Instagram objava nije potvrđena.

**WordPress:** posle konkretnog pregleda lokalnih članaka korisnik je odobrio unos na websajt. Prvo su sačuvani nacrti. Korisnik je zatim odobrio **„mozes da ih publishujes”** i oba članka su **objavljena 16. novembra 2026**:

| Članak | WordPress ID / pregled | Featured image |
| --- | --- | --- |
| Sony brings its Walkman-era headphone design back with the MDR-3R | `18672` · [javni članak](https://www.progresivnasuza.com/2026/11/16/sony-mdr-3r-walkman-usb-c-headphones/) | Sony blue/orange hero, media `18677` |
| Marsh releases Home as his Belgrade show moves to February 2027 | `18675` · [javni članak](https://www.progresivnasuza.com/2026/11/16/marsh-home-album-belgrade-february-2027/) | Zvanični plavi Dan Medhurst portret, media `18683` |

Oba su English, autor Luka Grozdanić; Sony kategorije Lifestyle/News, Marsh Events/News. Tagovi, excerpt i Yoast focus keyphrase/title/slug/description sačuvani i ponovo pročitani. Posle korisnikove korekcije zbog nedostajućih naslovnih preneto je svih šest fotografija u Suza Media Library, spoljne photo URL adrese u telu zamenjene lokalnim WordPress URL-ovima, obe featured slike sačuvane i proverene. Foto-krediti ostali vidljivi. Marsh sadrži zvanični Bandcamp Home player, album ID `1878398874`; reprodukcija proverena, zatim pauzirana. Desktop i stvarna mobilna širina 390 px provereni; nema horizontalnog prelivanja. **Objava oba članka potvrđena je WordPress porukom Post published i proverom javnih URL-ova.** Provereni su title, description, canonical, robots index/follow, postojeći NewsArticle schema i učitavanje svih fotografija. Screenshot dokazi: `website-articles/sony-published.jpg` i `marsh-published.jpg`. Ovo ne menja status Canve ili potvrđuje Instagram objavu.

Upload je proradio kada je korisnik sam omogućio **Allow access to file URLs** u ChatGPT Chrome ekstenziji. Detalji i asinhrona zamka pri čuvanju featured image-a su u [WordPress produkcijskoj referenci](wordpress-seo.md), ne ponavljati raniju tvrdnju da upload i dalje ne radi. Imagify je prikazao Invalid API key; nije menjan i nije sprečio unos već lokalno optimizovanih fotografija. To je odvojena moguća naknadna stavka, ne odobrenje za podešavanje plugina.

**Facebook, naknadno 16. novembra:** korisnik je izabrao samo **Marsh** za predloženi tok Page + grupa. Objavljeno kao Progresivna Suza na [Page-u](https://www.facebook.com/progsuza/posts/pfbid02o6MMBwSQWwzoWMGc8G5jK5T6Cmzn5rzR2CdtEn4bZWuvGaA4ptnC34LipjThkx2Kl) i [u Suza grupi](https://www.facebook.com/groups/progresivnasuza/posts/2186333518901059), uz kratak engleski tekst, javni članak i Photo: Dan Medhurst. Native Page composer **Share to groups** sa samo Suza grupom napravio je obe objave. Obe proverene na direktnim permalinkovima, uključujući sliku u link pregledu. Bez plaćenog boosta. Ovo nije trajno ovlašćenje da se svaki naredni članak automatski deli; Sony nije objavljen na Facebooku u ovom koraku. Potpuna evidencija i rešavanje praznog prvobitnog link pregleda: `website-articles/marsh-facebook-state.json`, uz dve `marsh-facebook-*-published.jpg` fotografije ekrana. Instagram/Canva status ostaje odvojen.

Dosije: `output/social-news-2026-11-16/` u Suza radnom projektu. `links.txt`, `research-notes.md` i `research/` čuvaju izvore, HQ poreklo i prethodne Canva preglede; `design-state.json` tačne aktuelne dizajne; `sony-mdr-3r-ready.zip`, `marsh-home-ready.zip` i `hq-materials-and-sources.zip` prethode najavljenim ručnim doradama. `website-articles/wordpress-state.json` čuva poslednje potvrđeno stanje članaka i media ID-jeve; `*-featured-final.jpg` i `*-featured-mobile.jpg` dokaz su završne provere. Status proveriti uživo pri nastavku, jer korisnik može sam menjati i WordPress.

## Anjunadeep Explorations 2027 i dnevne vesti, 16. novembar 2026.

Izvor: chat „Popravi korišćenje Suza skilla”, ID `01a1e666-98be-7bf2-a7e7-3186263e6646`. Korisnik je preneo Dotov srpski nacrt, zatražio samo website materijal i objavu, zatim dodatni video i fotografiju sa zvaničnog sajta. Završeni rezultat prihvatio je sa **„odlicno”**. Ovo je prihvaćen website primer, bez Canve ili potvrđene Facebook/Instagram objave.

- **Objavljen članak:** [Anjunadeep Explorations 2027: next package sale opens on 18 November](https://www.progresivnasuza.com/2026/11/16/anjunadeep-explorations-2027-november-package-sale/), post `18691`, English, Luka Grozdanić, Events/News. Yoast title, slug, keyphrase, description, excerpt i osam tagova sačuvani i pročitani; javni canonical, index/follow i NewsArticle provereni kroz browser.
- **Materijali:** zvanični banner kao featured image `18692`, lineup plakat `18694`, pa zvanični Anjunadeep **More Than A Festival | Explorations 2025 Aftermovie**, YouTube `YQhfK6aN__A`, uz pasus o lokacijama. Reprodukcija potvrđena u samom članku; 2025. jasno označena. Naknadno dodata 1920 × 517 panorama Gjipe plaže `18699`, pre odeljka o dolasku, sa vidljivim izvorom Anjunadeep Explorations. Individualni fotograf i godina snimanja nisu bili navedeni. Mobilni player 360 × 202,5 px i fotografija širine 360 px provereni pri viewportu 390 px, bez horizontalnog prelivanja; fizički telefon nije testiran.
- **Provera izvora:** homepage i zvanični plakat potvrđivali su 2027. i prodaju 18. novembra u 12:00 GMT / 13:00 CET. FAQ/travel sadržali su i starije delove; lineup je pročitan sa plakata, a zastarele transfer cene/satnice izostavljene. Datirani podatak nije potvrda buduće dostupnosti paketa.
- **Dosije:** `output/anjunadeep-explorations-2027/` u Suza projektu. `article.html` prati završnu foto/video verziju, `assets/*source-manifest.json` poreklo vizuala; `published-desktop.jpg`, `published-video.jpg` i `published-photo.jpg` su dokazi sukcesivnih verzija. `metadata.json` je raniji zapis prve objave i ne obuhvata sve naknadne foto/video dopune; za finalni sadržaj koristi HTML i proveri aktuelni sajt.
- **Dnevni zadatak:** alat je potvrdio kreiranje aktivne automatizacije `suza-dnevni-izbor-vesti`, „Suza: dnevni izbor vesti”, vezane za ovaj chat. Podešeno 09:00 Europe/Belgrade, izbor 5–8 kandidata i tri prioriteta, izvori i lokalni materijali u `output/daily-news/YYYY-MM-DD/`, uz učitavanje skilla. Vreme i broj kandidata bili su izbor asistenta, nisu posebno potvrđene trajne korisničke preference. Prvo izvršavanje i isporuka nisu provereni. Raniji Dot raspored nije bio dostupan za proveru; ne tvrditi da je zamenjen, ugašen ili da dupliranje ne postoji. Pre izmene/proširenja prvo proveri aktuelni raspored i zadatak.

## Ableton Live 13 i UI prikazi, 16. novembar 2026.

Izvor: isti chat `01a1e666-98be-7bf2-a7e7-3186263e6646`. Korisnik je prijavio da Dot nije završio unos. Pronađen je postojeći engleski nacrt `18702` sa tekstom, excerptom, tagovima i Yoast poljima, ali bez featured image-a i pratećih medija. Nacrt je dopunjen i objavljen, bez pravljenja duplikata. Korisnik je zatim tražio još UI shots, pa prihvatio završnu verziju sa **„odlicno!”**.

- **Objavljen članak:** [Ableton announces Live 13, with public beta available ahead of early 2027 release](https://www.progresivnasuza.com/2026/11/16/ableton-live-13-announcement-beta-features/), post `18702`, News, English, Luka Grozdanić. Primarne Ableton announcement/features/beta/shop stranice, Live/Push beta release notes i Beta FAQ provereni 16. novembra. Beta i planirani izlazak početkom 2027. jasno razdvojeni. Datirani navodi i popusti zahtevaju novu proveru pri kasnijem radu.
- **Prihvaćeni mediji i raspored:** studio featured fotografija `18706`; Step Sequencer `18708` uz svoj pasus, Looplet `18716` uz sound-design pasus, ARA 2/Melodyne `18712` uz ARA pasus, Multiband Rack/Transient Shaper `18714` uz mixing pasus. Sva četiri UI prikaza su 1920 × 1080, iz zvaničnog RGB press paketa; vidljivi captioni i „Screenshot: Ableton.” Tri naknadne slike otvaraju punu rezoluciju preko linka. Fotografija studija ima Ableton izvor; individualni fotograf nije pronađen u captions fajlu ili XMP-u. Zvanični video **What's new in Ableton Live 13? | Feature Overview**, YouTube `pVRmhPckOcQ`, postavljen pre Push odeljka; reprodukcija proverena i potom pauzirana. Sva četiri UI shota učitana na desktopu, 690 px, i pri mobilnoj širini 390 px, 360 px, bez prelivanja. Fizički telefon nije testiran.
- **Dosije:** `output/ableton-live-13/`. Završni `article.html` obuhvata dodatne UI shots; `before.json` i `before-ui-additions.html` prethodna stanja. `published-desktop.jpg` i `published-video.jpg` prikazuju prvu objavu, `published-ui-shots.jpg` završnu dopunu. `state.json` prethodi dodatnim UI shots. Originali i captions RTF su u `assets/`; izvor je [zvanični Live 13 press paket](https://cdn-resources.ableton.com/resources/press/press-releases/ableton_live13_press_kit_en.zip). Canva ili društvene objave nisu rađene u ovom obuhvatu. Pouke za sledeće website najave i Classic Editor su u [WordPress referenci](wordpress-seo.md).

## Praznine

Nema kompletnog odobrenog brand manifesta, vizuelnog pravilnika, završnih newsletter primera ili većeg korpusa različitih Party Guide captiona. YouTube, Apple, Facebook, grupa i label adrese sada su potvrđene. Jedan puni Party Guide caption proveren je na Instagramu i Facebooku; to nije veći nezavisan uzorak. Nisu pregledani svi finalni postovi prethodnih sezona, celokupan sadržaj Facebook grupe, kompletni video transkripti, Pulse epizode ili ceo label katalog. Prijavljeni pristup javnoj Facebook grupi i konkretna Marsh objava provereni su 16. novembra 2026, kako je zabeleženo iznad. Nekadašnje neslaganje SUZA017/018 na Bandcampu rešeno je 23. novembra 2026: Vortex je SUZA017, a Rockka Coil dodat kao SUZA018; vidi [Bandcamp stanje](records-bandcamp.md#potvrđeno-stanje-23-novembar-2026). Naziv Sound/Sonic Passage ima ranije zabeležena neslaganja. Dopunjavati stvarnim primerima i korekcijama, bez nagađanja.


## Calendar festivali 2027: pripremljeno, 21. novembar 2026.

Korisnik je tražio Anjunadeep i Balance 2027 u kalendaru. Provereni zvanični izvori: [Anjunadeep Explorations](https://anjunadeep.com/gb/events/explorations), 10–15. jun 2027, Dhërmi, Albanija; [Balance Croatia](https://www.balancecroatia.com/), 5–9. avgust 2027, The Garden Resort, Tisno, Hrvatska. Preuzeti zvanični lineup posteri; 58 phase-one artist zapisa za Anjunadeep i 97 za Balance. Anjunadeep novembarska prodaja označena kao rasprodata; nije dodat neproveren Tickets CTA. Balance koristi prodajni URL povezan sa zvaničnog sajta, bez tvrdnje o checkout raspoloživosti.

Lokalno pripremljeni `website-redesign-2026/suza-festivals-2027-2026-11-21.zip` i dosije `website-redesign-2026/festivals-2027/` (`additions.json`, sveži pre-change javni JSON snapshoti, originali postera, `deployment.json`). Paket ima samo pet fajlova: dve slike i tri JSON fajla. Sačuvana sva 24 postojeća eventa, lokalno ukupno 26; dodati junski/avgustovski filteri i Dhërmi geolokacija. ID-jevi: `anjunadeep-explorations-2027`, `balance-croatia-2027`.

**Objavljeno i javno provereno 21.11.2026. oko 01:26 CET:** posle početnog odbijanja uploada korisnik je izričito potvrdio „da objavi ova dva festivala ne znam zasto vec nisi”. Ponovo provereni sveži javni podaci, bez međuvremenih promena. Paket raspakovan u postojeći Party Guide; svih pet javnih fajlova odgovara lokalnim SHA-256 vrednostima. Anonimni Calendar prikazuje oba festivala sa punim datumima, učitanim posterima i zvaničnim linkovima; javni feed ukupno 26 događaja. WP Rocket potvrdio cache clear. Dokazi: `festivals-2027/deployment.json` i `published-calendar.jpg`; ledger dopunjen sa oba published ID-ja. Ranija blokada je istorijska i ne zahteva novu potvrdu za već izvršenu objavu.
