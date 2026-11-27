# Suza Website 3.0: redizajn, prototip i promocija

Za novije potvrđeno stanje obnove arhive, EN/ES verzija, isključenog srpskog i uklonjenih ID Finder postova pročitaj [Arhiva, jezici i izdvojeni ID Finder, 27. novembar 2026.](arhiva-jezici-i-id-finder.md). Raniji opisi prototipa i otvorenih odluka ispod ostaju datirana istorija, ne aktuelni status produkcije.

Stanje sačuvano 13. novembra 2026. na izričit zahtev korisnika „updateujes skills sve ovo poslednje”. Izvor su ovaj razgovor o redizajnu, potvrđene korisničke korekcije, lokalni kod i provera objavljenog internog prototipa. Ovo je lični Suza projekat, odvojen od Suza Studija i Ecom Wizards sadržaja.

## Gde nastaviti

- Projekat: `/Users/lukagrozd/Documents/ChatGPT/Suza/website-redesign-2026/`.
- Izvor koji se objavljuje: `dist/`, devet HTML stranica i zajednički CSS/JS/assets. Lokalni preview u ovoj sesiji bio je `http://127.0.0.1:4326/`; prvo proveri da li server još radi.
- Prenosiva naslovna: `Suza-2026.html`, sa ugrađenim resursima i linkovima ka `dist/`. Kod zajedničkih promena headera, stilova ili skripti uskladiti i ovu kopiju.
- Interni hosting: https://www.progresivnasuza.com/AI-Suza/ . Zaštićen lozinkom; nije javno lansiranje novog glavnog sajta.
- Lokalni dosije promotivnog karusela: `/Users/lukagrozd/Documents/ChatGPT/Suza/output/suza-website-3-0-social-2026-11-13/`.

Pre novog rada pročitaj stvarni kod i datirane izvore. Brojevi ispod opisuju snapshot prototipa, ne kompletnu živu WP arhivu niti obećani konačan obim.

## Potvrđeni dizajn i navigacija

Korisnikov pravac je „Editorial club”: tamna osnova, velika tipografija, crveni akcent i autentične fotografije. Traži moderniji, fluidniji sajt sa tranzicijama, uz diskretan Apple-like liquid glass refresh. Coverflow je prihvaćen za muzičke trake i za vrh Listen/Watch arhiva. Waveform treba da bude elegantan, a glavni artwork vizuelno snažan.

Aktuelni header:

- Levo samo originalni Suza znak, bez teksta „Progresivna Suza”.
- Glavne stavke su centrirane u odnosu na ceo header: **Read, Listen, Watch, Records, Shop, About Us**. Tačna kapitalizacija je **About Us**. Read je zamenio naziv Editorial.
- Desno su pretraga, mali zupčanik za Settings, **Contact uz Social** i mobilni meni kada je potreban. Settings objedinjuje promenu akcenta i Motion on/off; Color i Motion nisu zasebne stavke u headeru.
- Akcenti: crveni, plavi i žuti. Izbor boje se čuva u browseru. Podržati pauziranje animacija i reduced-motion preference.
- Community nije glavna navigaciona stavka. Facebook Community ostaje u Social dropdownu, uz Instagram, Facebook, SoundCloud, YouTube, Apple Podcasts, Bandcamp, Beatport i link ka svim kanalima. Platforme imaju svoje ikonice.
- Duge dijagonalne strelice zamenjene su malim jednostavnim chevron-om. Na platformskim linkovima koristiti originalne platform icons. Usmerene strelice za listanje i skrolovanje imaju svoju funkciju i nisu isto što i odbačeni outgoing znak.
- SoundCloud, Beatport i slična polja pri hover/focus imaju blag sjaj u boji platforme.
- Pokretna topic traka koristi tačke između tema, bez zvezdica i # ukrasa. Tema može da vodi na relevantan sadržaj/tag.

Glavni raspored je u `liquid-glass.css`, Settings u `theme.js/css`. U ovom prototipu glavni desktop meni prelazi u kompaktan meni ispod 1000px da ne bi preklapao desne kontrole. Ne proglašavati taj breakpoint trajnim pravilom za druge projekte.

## Read, autorski Features i single post

- Postoji zasebna `read.html` arhiva sa kategorijama, pretragom i učitavanjem dodatnih članaka. Snapshot sadrži **131 javni članak**; to nije popis svih WP postova.
- Korisniku su autorski **Features** posebno važni. Velika istaknuta sekcija nalazi se pri vrhu Read stranice, pre ostatka aktuelnih priča. Snapshot ima 14 Features članaka, uz preklapanje kategorija.
- Odabrani primeri su My Progressive Story: Sasha, John Digweed, Hernán Cattáneo i Nick Warren, Guy J All Night Long u Barutani i Gizmov Cultural time machine. Četiri My Progressive Story teksta potpisuje **Džemil Huseinović**, potvrđeno iz tela članaka, ne iz WP uploader naloga. Izvori su u `read-sources.json`.
- Duži naslovi, naročito Deep Dish i Jamie Stevens & Danny Bonnici, ne smeju da pomeraju fotografije i ruše poravnanje grida. Korisnik je tražio smanjenje naslova gde je potrebno.
- Single post primer postoji u `post.html`, sa deljenjem na društvenim mrežama i korigovanom širinom/položajem teksta. To nije dokaz da je kompletna arhiva već preseljena u nove single stranice.

## Listen, Watch, sezone i platformski linkovi

Snapshot `archive-data.json/js` ima 509 zapisa: **500 audio epizoda i 9 Diary videa**. Arhive imaju coverflow u vrhu i listing ispod. Sačuvati razliku između serijala i guest/host mikseva.

Potvrđene granice:

| Serijal | Pravilo |
| --- | --- |
| Progressive Tales | Arhiva po sezonama; u snapshotu poslednja sezona je 09. |
| Elevation Series | Epizode 01–40 pripadaju prvoj sezoni. |
| Rove | 00–07 je Season 01; 08–15 je Season 02. Korisnik izričito potvrdio. U aktuelnom RSS uvozu su 09–15, pa ne izmišljati ostale snimke. |
| Progressive Diary | **Nema sezone.** |

Katalog koji je korisnik dostavio: https://docs.google.com/spreadsheets/d/1CocQRSTSgUJ6yVPDlsReWeg3fAkXMYjqdj9Z_XH-9V8/edit . Ne tražiti granice Rove ponovo ako se obuhvat nije promenio.

- Linkovi za slušanje na SoundCloudu i Apple Podcasts nalaze se direktno u audio listing karticama, uz platform icons, kao i u relevantnim detaljima/playerima/profilima.
- **499 od 500** audio epizoda ima potvrđen direktan Apple episode link. Nedostaje `sc-1370143768`, „129 Host Mix I Progressive Tales with Igor D.”. Ne izmišljati Apple ID i ne predstavljati show link kao direktan link epizode.
- Spajanje radi preko izvornog SoundCloud URL-a/ID-a. Pravila i tragovi: `episode-platforms.js/css`, `apple-episode-sources.json`.
- Raniji plan Beatport tracklisti zamenjen je implementacijom od 20–21. novembra 2026. Za važeća pravila, prikaz i dokaz objave čitaj [trackliste i artworke](#trackliste-artworki-i-episode-dialog-2021-novembar-2026).

## Artisti i atlas

- Korisnik želi da klik na ime artista, gde god ima smisla, otvori profil sa njegovim sadržajem kod Suze: miksevi, tekstovi, intervjui, video, izdanja i događaji.
- Snapshot sadrži **545 profila**, veliku mrežu sa pretragom/filterima i map prikaz. Biografije, lokacije i mreže nisu kompletne za svih 545; ne popunjavati nagađanjem.
- Instagram, Beatport, SoundCloud i Facebook vezivati samo kada je identitet potvrđen. Mapa koristi potvrđene lokacije, bez izmišljenih koordinata.
- Zajednički profil je u `artist-profiles.js/css`; podaci u `artist-atlas-data.js`, `artist-locations.js`, `artist-socials.js`. Istorijski uvozi i kanonski ID-evi se čuvaju.
- Imena unutar sadržajnih kartica ne smeju da naprave ugnježdene linkove/dugmad ili da izgube prvobitni klik kartice. Prva imena članova tima nisu automatski artist identiteti. Team sekcija je označena `data-no-artist-links`.

## About Us i tim

Aktuelni redosled sekcija i sticky navigacije je **Our story, Timeline, Events, Team, Press kit**. Na telefonu je kompaktan dropdown sa aktivnom sekcijom. Stari niz od četiri velika tekstualna linka sa strelicama uklonjen je.

- **Team ide posle Events**, po izričitom korisnikovom izboru. **Suza world je uklonjen** i iz sadržaja i iz navigacije.
- Priča treba da se otkriva tokom skrolovanja, sa godinama, timeline-om, tranzicijama i arhivom događaja. Postoji 54 događaja u snapshotu. Korisnik je za arhivu žurki dostavio: https://docs.google.com/spreadsheets/d/1-1IsNgzKAq6l8lXFuAVUsftcpzN5vObHJTbkk7Y4-6M/edit?gid=976300515#gid=976300515 .
- Sedam potvrđenih članova i poslednje uloge čitati iz [konteksta](kontekst.md#tim-potvrđen-13-novembra-2026); prikaz je abecedan. Igor i Ognjen imaju menadžersku ulogu uz hosting, **Podcast Manager & Host**.
- Fotografije, prezimena i dodatne biografije tima nisu dostavljeni. Ne izmišljati ih; inicijali su legitimni placeholderi.
- Press kit i brending ostaju na About Us: **Suza, Progressive Tales, Progressive Diary i Suza Records**. Koristiti originale, ne generisane zamene logotipa.

Relevantni fajlovi: `about.html`, `about.js`, `about-section-nav.js/css`, `about-team.js/css`, `team-data.js`, `events-history.js/css`, `about-brand.css`.

## Contact

- Stranica sa odvojenim kontaktom za opšte upite i demos, formom i mrežama postoji.
- Uklonjeni su prečaci **Press kit**, **Use the demo form** i **Find us on your platform**. To ne uklanja formu ili ostatak kanala sa stranice, niti press kit sa About Us.
- Forma u prototipu priprema poruku i otvara korisnikovu mejl aplikaciju. Serversko slanje, SMTP i dostava nisu implementirani.

## Records, Shop, knjiga i oglasi

- Za svaki release traženi su Beatport, SoundCloud, Spotify i Apple Music linkovi sa platformskim ikonicama. Po nalogu je završen **jedan primer**, Carlos Bacchüs / Vhagar EP (`release.html`, `release-links.js`). Ostali nisu time kompletno povezani.
- Shop je obavezna glavna navigaciona stavka. **Hernánova knjiga je prodajni prioritet**, sa velikom zasebnom sekcijom/stranicom i 3D listanjem malog uzorka.
- Originalna knjiga je na `/Volumes/Suza/0. Progresivna Suza/Hernan Knjiga`. Dozvoljen i već korišćen uzorak: korica, poleđina i dva dvostranična prikaza **8–9 i 238–239**. Korisnik izričito traži vrlo malo stranica zbog copyrighta. Ne proširivati pregled na celu knjigu i ne redizajnirati originalnu koricu.
- Tri „More from the Suza shop” polja imaju code-native fluid glass grafike: tekstilna traka za Brendly, fluid bubbles za Redbubble, staklasti vinil za Records. `shop-glass.css` i `shop-refresh.js`; pratiti promenu akcenta i Pause motion.
- Kupovina trenutno vodi ka postojećim prodavcima/platformama. Sopstveni checkout, porudžbine, plaćanje i dostava nisu napravljeni.
- Prostori za banere su pripremljeni kao prototipske pozicije. To nije aktivacija Google Ads/AdSense niti potvrda reklamnoga naloga.

## Poslednji potvrđeni upload, 13. novembar 2026

Korisnik je izričito zatražio da se najnovija verzija opet podigne kao prethodna. cPanel: `https://host134.dwhost.net:2083/`, File Manager folder `public_html/AI-Suza`. Novi ceo paket je poslat i raspakovan u tom folderu; stari arhivski ZIP ostao je sačuvan. Glavni WordPress sajt nije zamenjen.

- Objavljeni paket: `website-redesign-2026/suza-internal-prototype-2026-11-13-v2.zip`. U trenutku uploada 766 fajlova, 59,279,438 bajtova. `suza-internal-prototype-2026-11-13.zip` je lokalni puni radni paket; delimični paket je `suza-read-apple-artists-update-2026-11-13.zip`.
- ZIP sadrži sadržaj `dist/` neposredno u korenu, **bez `.htaccess` i auth fajlova**. Sačuvana postojeća zaštita foldera. Ne raspakivati u `public_html` glavnog WP-a i ne prepisivati njegov `.htaccess`.
- Native File Manager lokacija koristi home-relative `public_html/AI-Suza`. U ovoj sesiji povratni URL sa punim `/home/progresi/...` parametrom prikazivao je home sadržaj; proveriti vidljivi location field i folder pre bilo kakve mutacije.
- Provereno na hostingu: nova naslovna i header, Read/Features, About Us redosled i uloge tima, Contact uklonjeni prečaci. Anonimni GET na `/AI-Suza/` i `read.html` vratio je **401, Basic realm Suza internal prototype**. Početni HEAD/default Python agent dobio je 403; to nije bio dokaz kvara sajta. Kredencijali nisu potrebni za anonimnu proveru.
- Završni screenshot posle uploada nije sačuvan: Computer Use je prekinut kada je Chrome prešao na adresu na kojoj automatizacija nije dozvoljena. To ne poništava prethodno potvrđeni upload i stranice. Ne pokušavati zaobilaženje zabrane.
- Odobrenje ovog uploada odnosi se na tu sesiju. Za sledeći hosting write pratiti aktuelni korisnikov nalog i AGENTS pravila. Ne tražiti ponovo odobrenje kada je konkretan deploy već izričito naložen.

## WordPress i budući CMS: odluka je otvorena

Korisnik je pitao kako pretvoriti prototip u WP temu, a potom da li je WP uopšte potreban. **Nije izabrao konačnu arhitekturu niti naložio migraciju.** Ne započinjati preseljenje baze ili promenu glavnog sajta iz tog savetodavnog razgovora.

Asistentov predlog je bio custom WP tema sa zasebnim Suza Core pluginom za epizode/artiste/izdanja, uz zadržavanje postojećih interakcija. Razmotreni su i zaseban frontend sa WP CMS-om, odnosno drugi CMS. Moderniji dizajn i animacije sami po sebi ne zahtevaju promenu CMS-a; odlučivati prema uređivačkom procesu, postojećoj arhivi i održavanju. Shop zahteva posebnu odluku o eksternoj prodaji ili sopstvenom checkoutu.

Okvirna procena iz razgovora, **nije rok ili prihvaćena ponuda**: prva funkcionalna WP celina 3–5 radnih dana, kompletan obim 3–5 nedelja fokusiranog rada, zavisno od audita, jezika, migracije i prodaje. Predložen početak bio je audit i zaštićena razvojna kopija, pa Read/single članak kao prva povezana celina. To još nije urađeno.

## Promotivni karusel Website 3.0

Korisnik je tražio malu prezentaciju za mreže. Pripremljen je lokalni **nacrt od šest statičnih slajdova 1080 × 1350**, na engleskom: naslovna Suza Website 3.0, Listen/Watch, Read/Features, artist atlas, Shop i završno pitanje publici.

- `output/suza-website-3-0-social-2026-11-13/overview.jpg`: kontaktni pregled.
- `slides/01.png` do `06.png`: pojedinačne slike, proverene dimenzije.
- `suza-website-3-0-carousel.zip`: šest PNG-ova i `caption.txt`.
- `carousel.html`: samostalni izvor sa ugrađenim fontovima/slikama, tekst ostaje u HTML-u; `build.py` pravi ovaj konkretan raspored. `assets/` čuva stvarne snimke sajta 1600 × 1100 i originale brenda.
- Stil nacrta: tamna osnova, crveni arhivski slajd, svetli Shop slajd, Telegraf i Monument Extended, originalni logo, mali hashtag i postojeći SWIPE SVG. Na svetloj podlozi korišćena je crna varijanta SWIPE-a radi kontrasta. To nije novi obavezni template ili obavezan broj slajdova za druge Suza teme.
- **First look / In the making je asistentov izbor za ovaj nacrt**, jer nema potvrđenog javnog lansiranja. Korisnik još nije odobrio konačan copy i dizajn. U objavi nema interne adrese prototipa ni izmišljenog datuma lansiranja.
- Canva import ovog HTML-a automatski je odbijen pre izvršenja: interni prototype screenshots i brending ne smeju se poslati u Canvu bez izričitog korisnikovog odobrenja za taj payload/destinaciju. Zatraženo je odobrenje za slanje šest slajdova, snimaka i logotipa u korisnikov Canva nalog. **Odobrenje još nije dobijeno. Ovaj zahtev za dopunu skilla nije takvo odobrenje.**
- Canva dizajn nije kreiran, nema design ID-a, native Canva exporta ni Instagram objave. Ne predstavljati lokalne browser rendere kao native Canva PNG-ove i ne proglašavati ovaj nacrt odobrenim primerom u biblioteci.

Sledeće po stvarnom nalogu: dorade karusela, ili Canva uvoz kada bude izričito odobren, ili nastavak prototipa. Ovaj spisak otvorenih poslova opisuje stanje 13. novembra; noviji status tracklisti i lansiranja nalazi se ispod. Migracija CMS-a i svi Records linkovi ne smatraju se završenim bez dodatnog dokaza.

## Najava novog sajta za vikend, dogovor 20. novembra 2026.

Korisnik je izričito tražio da zapamtimo ovaj razgovor za pripremu najave tokom vikenda 21–22. novembra 2026. Ovo je brief za nastavak, bez zakazane objave ili podsetnika i bez konačno odobrenog copy-ja/dizajna.

- Najava obuhvata novi sajt i promene u odnosu na prethodni: Listen arhive i sezone/filtere, Watch/Progressive Diary, Read i autorske tekstove, Calendar/Party Guide sa mapom i kartama gde su dostupne, Suza Recommends, Records/Cover Flow, obnovljenu galeriju, Shop/Hernánovu knjigu i mobilni prikaz/podešavanja. Predlog je karusel sa stvarnim prikazima funkcija i prateći engleski caption; broj i raspored slajdova još nisu finalni.
- Glavna predložena poruka: muziku, priče, razgovore, događaje i fotografije stvarane tokom godina sada je lakše pronaći i istražiti. Calendar, arhive i fotografije su konkretni razlozi za posetu.
- **Španski obavezno uključiti u najavu.** Korisnik je rekao „ubacen ce biti i spanski”. Najava treba da predstavi englesku i špansku verziju kada španska bude dostupna; ova izjava potvrđuje plan, ne već završenu implementaciju. Pre finalnog copy-ja proveriti dostupnost.
- **Dodati teaser da uskoro stiže nekoliko novih aplikacija unutar sajta.** Direktno od korisnika: „a uskoro i nekoliko novih aplikacija unutar sajta”. Ne izmišljati nazive, funkcije ili datum. Radni predlog engleskog završetka: “And there’s more on the way: new apps within the Suza website, coming soon.” To je nacrt, ne odobren finalni tekst. Aplikacije jasno predstaviti kao budući dodatak.
- Ranija napomena iz ove reference da javno lansiranje nije urađeno opisuje stanje 13. novembra. Noviji lokalni `website-redesign-2026/SPISAK-IZMENA.md`, ažuriran 20. novembra, beleži lansiranje i proveru objavljenih izmena. Za konkretne aktuelne funkcije koristiti taj spisak i live proveru. About Us je prema tom spisku Coming soon, Instagram feed odložen; ne najavljivati ih kao završene funkcije.

Izvor: direktan dogovor u ovom chatu 20. novembra 2026, završen zahtevom „zapamti sve ovo za najavu za vikend, i spanski i teaser za nove aplikacije”.


## Trackliste, artworki i episode dialog, 20–21. novembar 2026.

Izvor: direktne korisnikove korekcije u ovom chatu i proverene objave u lokalnim dosijeima `website-redesign-2026/tracklist-capitalization-2026/`, `tracklist-artworks-round2-2026/` i `tracklist-labels-2026/`.

- Prikaži dostupne trackliste kroz celu arhivu u uređenim redovima sa brojem, izvođačem, naslovom, mix verzijom, labelom, artworkom i Beatport akcijom. Puni opis i tracklista pripadaju postojećem episode dialogu; ne teraj posetioca na još jednu stranicu. Ukloni duplirani sirovi RSS tekst trackliste i platformski promotivni footer iz kratkog opisa kada je sadržaj već prikazan strukturisano. Sačuvaj stvarni urednički uvod i korisne artist linkove.
- Potvrđen direktan Beatport link ima prednost. Za identifikovane trake bez potvrđenog izdanja korisnik je odabrao **Search Beatport** sa tačnim izvođačem, naslovom i verzijom. ID, demo i neobjavljene trake ostaju bez prodajnog linka. Labele linkuj na njihove potvrđene Beatport stranice; ne nagađaj ID-eve iz sličnog naziva.
- Aktivno traži omote za tačno izdanje/verziju, uz proveru izvođača i remix kredita. Druga pretraga kroz Beatport, izdavača/Bandcamp i Deezer release podatke dala je dodatne potvrđene omote; prvi neuspešan rezultat nije dokaz da artwork ne postoji. Čuvaj poreklo slike, ali **cover nije klikabilan link ka nepoznatom izvoru**. Korisnikova zabrana odnosi se na spoljne klikove sa covera, ne na korišćenje proverene slike kao vizuelnog materijala.
- Gde nema odgovarajućeg artworka ili slika ne može da se učita, prikaži **sivi kvadrat sa bledim Suza logom**, bez praznog prostora ili izmišljenog omota.
- Naslove traka i mix verzije prikaži sa velikim početnim slovima: **Kalua Islands**, **Paronator Remix**, **Original Mix**. Ovo je promena prikaza kroz sve trackliste, ne preimenovanje artista, menjanje kredita ili masovno menjanje izvora. Sačuvaj akronime i stilizovane artist nazive. Aktuelni PHP renderer koristi `suza_tl_display_case`; sirovi podaci, ključevi artworka i prodajni upiti ostaju stabilni.
- Snapshot posle objave: 504 trackliste, 7.158 redova; 3.863 pojavljivanja traka imaju potvrđen artwork. Ovo je datirani rezultat, ne obećanje da svaka traka ima omot. Renderer je `website-redesign-2026/wordpress/tracklists/suza-tracklists.php`; pre nove izmene pročitaj aktuelnu verziju, ne vraćaj stariji ZIP.
- Za članke proveravaj pojedinačni social/OG thumbnail; korisnik ne želi generički Suza thumbnail kada članak ima sopstvenu sliku. Provera samo homepage kartice nije provera share preview-ja.

## Instalacioni ZIP-ovi na hostingu, 21. novembar 2026.

ZIP-ovi preneti kroz cPanel služe za isporuku; raspakovani PHP/JS/CSS i slike pokreću sajt. Posle potvrđenog raspakivanja i javne provere primenjeni ZIP nije runtime zavisnost. Pre predloga čišćenja razdvoji instalacione pakete od rezervnih kopija (npr. `before-`), potvrdi dostupnost potrebnih lokalnih kopija, a jedine backup kopije prvo sačuvaj van hostinga. Ne briši raspakovane pluginove i assete.

Korisnik je potom izričito zatražio brisanje nepotrebnih ZIP-ova uz lokalne backup kopije, 21.11.2026. Preuzeto i lokalno sačuvano svih 25 paketa iz `/home/progresi`, uključujući obe `before-` kopije; provereni ZIP CRC i SHA-256 identičnost sačuvanih kopija. Folder `website-redesign-2026/backups/cpanel-zips-2026-11-21/` sadrži arhive, `manifest.json` i `cpanel-after-cleanup.jpg`. Paketi su premešteni u cPanel korpu, nisu trajno obrisani; potvrđeno nula tih ZIP-ova u izvornom folderu. Raspakovani sajt nije menjan. Ovo je završen datirani posao, ne trajni nalog za buduća brisanja.
