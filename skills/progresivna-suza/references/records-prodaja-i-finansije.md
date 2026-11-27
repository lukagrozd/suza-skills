# Suza Records: prodaja i finansije

Dogovor i početna provera: 23. novembar 2026, razgovor o izvlačenju prodaje i sređivanju finansijske tabele. Poslednja korisnikova instrukcija: sačuvati ovaj postupak za buduća ažuriranja; Label Engine se više ne koristi i ne proverava se ponovo.

## Kanonska tabela i izgled

[Suza Records](https://docs.google.com/spreadsheets/d/1gmI6im5SiPCN-lu4_INZ8XUZ1TCUIkqy5kD7WTICvMY/edit), spreadsheet ID `1gmI6im5SiPCN-lu4_INZ8XUZ1TCUIkqy5kD7WTICvMY`.

- **Sales**, sheetId `311123202`: prodaja po izdanju. Raniji nazivi istog taba: „Prodaja po izdanju” i „Sales by Release”.
- **Finances**, sheetId `1200013366`: tantijeme, Bandcamp prihodi, istorijske Label Engine isplate i troškovi. Raniji naziv: „Sales ”, sa razmakom na kraju.
- Nazive i raspored ponovo pročitaj iz metadata pre izmene. Tab „Sales Old” je korisnik obrisao; nijedan aktivan tab ne sme zavisiti od njega.
- Ažuriraj postojeći Google Sheet nativnim Google konektorom. Koristi Google Workspace/Sheets veštine; ne pravi novu kopiju radne knjige za rutinsko ažuriranje.
- Sav sadržaj tabele je na **engleskom**. Sa korisnikom razgovaraj na srpskom.
- Sačuvaj stil ostalih tabova: Calibri 10, tamnosiva zaglavlja sa belim tekstom, srednjesivi total redovi, crne ivice tabela i odgovarajuća poravnanja. Proveri čitljivost u nativnom prikazu.
- Sales nema status kolonu, posebnu kolonu za kupovine celih EP-jeva niti novčane iznose. Novac pripada tabu Finances.

## Label Engine: zamrznuta istorija

**Ne koristi se više. Pri budućim ažuriranjima ne pristupaj Label Engineu, ne pretražuj stare mejlove i ne proveravaj njegove cifre ponovo, osim na nov izričit zahtev korisnika.** Ova instrukcija zamenjuje raniji postupak provere starih reportova u Suzinom Gmailu.

- Količine za SUZA001–SUZA007 su obični brojevi: **42, 73, 69, 10, 132, 35, 11**; ukupno **372 trake**. Nema formula ka arhivskom tabu.
- Finances čuva **296,56 EUR** kao fiksnu istorijsku vrednost. Ne povezuj taj iznos sa drugim tabom i ne dodaj ga ponovo prilikom osvežavanja Proton/Bandcamp podataka.
- Sačuvaj postojeću napomenu o poreklu: četiri zabeležene EUR isplate su 53,00 + 161,96 + 61,52 + 20,08. Za poslednje tri je 23.11.2026. pronađena potvrda; EUR protivvrednost prve isplate od 53,00 nije potvrđena, dok je mejl potvrdio 56,69 USD. Ne predstavljaj zamrznuti EUR zbir kao potpuno verifikovan ili kao ukupno zarađene tantijeme.
- Postojeće izvore i beleške možeš zadržati; njihovo postojanje nije zahtev za novu proveru.

## Sales: sve količine u trakama

Kolone dogovorene 23.11.2026:

`Catalog | Release | Release Date | Proton Track Sales | Label Engine Track Sales | Bandcamp Track Sales | Total Track Sales | Proton Streams`

1. **Proton:** u prijavljenom SoundSystemu otvori [label Performance](https://soundsystem.protonradio.com/main.php?tab=labels&label_id=3111#performance), odaberi Releases, sve prodavnice i zemlje i ceo period od 01.01.2022. do poslednjeg dostupnog dana. Podrazumevani period je poslednjih šest meseci i nije lifetime zbir. Prikaži sve redove, ne samo prvih deset. Zabeleži stvarni datum preseka.
2. **Bandcamp:** na [Sales stats](https://progresivnasuza.bandcamp.com/stats#zsales) izaberi all-time i all. Izvuci kupovine celih izdanja i kupovine pojedinačnih traka, pa ih poveži sa izdanjima.
3. **Obavezna konverzija:** `Bandcamp Track Sales = broj kupovina celog izdanja × broj traka na tom izdanju + pojedinačno kupljene trake`. Broj traka proveri na Bandcamp tracklisti izdanja koja imaju EP prodaju. Ne pretpostavljaj isti broj traka za svaki EP. Ne koristi downloads umesto purchases i ne broji ponovo trake preuzete u sklopu kupljenog EP-ja.
4. Prikaži jednu Bandcamp količinu u trakama. Primer: Hobin Rude, Dies Melior, 5 kupovina EP-ja sa 3 trake + 4 pojedinačne kupovine = **19 traka**. Realize na Bandcampu ima 2 trake, dok većina tada proverenih EP-jeva ima 3. Sačuvaj objašnjenje računice u cell note kada pomaže proveri.
5. `Total Track Sales = Proton + istorijski Label Engine + Bandcamp`. Streamovi ostaju odvojeni. Ne dodaj stare Proton/Bandcamp zbirove preko novih all-time brojeva.
6. Povezuj po nazivu i izvođaču kada se kataloški brojevi razlikuju. Potvrđeno 23.11.2026: Bandcamp Vortex nosi `[SUZA018]`, ali odgovara Proton SUZA017. Proton SUZA030 = Double Absence, SUZA031 = Frozen Memories; u planu izdanja oznake su obrnute. Ne menjaj izvorni katalog niti plan samostalno; sačuvaj napomenu.
7. Nula znači da pregledani izvor nema prodaju za izdanje; prazno polje može značiti nedostupan period ili neprimenjiv podatak. Ne izmišljaj prodaju za buduća izdanja.

Datirani kontrolni zbir, nije trajna ciljna vrednost: Proton do 22.11.2026. **2.721 traka**, Bandcamp all-time do 23.11.2026. **135 traka**, Label Engine **372**, ukupno **3.228**; Proton Performance prikazao je **241.610 streamova**. Nove rezultate proveravaj prema novom izveštaju, bez vraćanja na ove stare brojeve.

## Finances: prihod, isplata i valuta

- **Proton finansije** uzimaj iz [Accounts → Royalties](https://soundsystem.protonradio.com/main.php?tab=accounts#royalties-tab), ne iz Performance količina. Pročitaj sve dostupne kvartale i njihove statement linkove. Razlikuj obračunate tantijeme, iznose koje Proton označava kao plaćene i iznose koji čekaju isplatu. Ne prikazuj neobjavljen kvartal kao potvrđenu nulu.
- Sačuvaj originalni unos uz provereni iznos i razliku kada koriguješ broj. Izvori su dostupni direktno u tabeli. Podaci označeni PAID na Protonu nisu sami po sebi dokaz neto priliva na banku posle PayPal/FX troškova.
- **Bandcamp finansije:** na [Tools → Sales Reports](https://progresivnasuza.bandcamp.com/tools#sales) izvezi Revenue summary za ceo period, All items, Worldwide. Izvoz je CSV; u proveri 23.11.2026. koristio je UTF-16. Saberi po valuti, bez duplog sabiranja total redova.
- Razlikuj `Gross revenue` sa porezom, porez, prodaju bez poreza, Bandcamp revenue share, payment processor fees, collection society share i `Net revenue`. Bandcamp Sales stats nije neto prihod. Net revenue iz izvoza nije automatski potvrđena isplata na račun.
- USD i EUR vodi odvojeno. Ne sabiraj valute i ne izmišljaj kurs ili profit. Ako korisnik naknadno traži konverziju, dogovori/proveri osnov i datum kursa za taj zadatak.
- Sačuvaj sve troškove koje je korisnik uneo. Dodatne neoznačene iznose ne tumači sam kao troškove, povraćaj ili učešće drugog lica. U početnoj tabeli je 38 troškova ukupno **1.807 EUR**, a dodatnih **171 EUR** bilo je neoznačeno i izdvojeno iz zbira troškova.
- Zadrži formule unutar aktivnog taba za zbirove i obračune; Label Engine osnovne vrednosti ostaju fiksne. Locale je `sr_RS`: višeargumentne formule koriste `;`, npr. `=ROUND(D19-C19;2)`. Posle izmene proveri efektivne vrednosti i greške formula.

### Provereno stanje 23.11.2026.

- Proton: 17 kvartala, 2022 Q3–2026 Q3, ukupno **1.696,47 USD**. Od toga PAID **1.442,13 USD**, PENDING **254,34 USD** za Q3 2026.
- Ispravke početnog unosa: 2023 Q4 **59,98 → 56,98 USD**, 2024 Q3 **119,15 → 119,03 USD**. Ukupna korekcija **−3,12 USD**. Pri sledećem osvežavanju proveri aktuelne izvore, ne dodaj korekciju drugi put.
- Bandcamp, 01.12.2021–23.11.2026, 43 stavke, sve EUR: gross sa porezom **294,90**, porez **25,90**, prodaja bez poreza **269,00**, Bandcamp share **40,05**, processing fees **17,36**, collection society share **0,00**, neto **211,59**. Ranijih **185 EUR** sačuvano je samo za poređenje jer period i osnov nisu bili dokumentovani.
- Gornji finansijski iznosi su datirani rezultati, ne fiksne vrednosti za buduće Proton/Bandcamp izveštaje. Samo Label Engine ostaje zamrznuta istorija po korisnikovoj instrukciji.

Zahtev da se postupak sačuva u skill nije nalog za automatska ili periodična ažuriranja. Kada korisnik zatraži sledeće osvežavanje, menjaj samo tražene tabove i proveri nativni readback i izgled.
