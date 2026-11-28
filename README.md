# Suza Skills

Zajednički postupci, pravila i odobreni primeri za rad na Progresivnoj Suzi. Paket sadrži sedam povezanih skillova za lokalni Codex projekat.

## Skillovi

| Skill | Šta pokriva |
| --- | --- |
| [progresivna-suza](skills/progresivna-suza/SKILL.md) | Zajednički ton, identitet, jezici, tačnost, ovlašćenja i povezivanje kompletnog content paketa. |
| [suza-records](skills/suza-records/SKILL.md) | Masteri, metapodaci, Proton, privatni promo, YouTube, Bandcamp, feedback i finansije labela. |
| [suza-tales](skills/suza-tales/SKILL.md) | Progressive Tales epizode, artist materijali, host/guest trackliste i platformski opisi. |
| [suza-editorial](skills/suza-editorial/SKILL.md) | Istraživanje vesti, intervjui, Calendar, Recommended i EN/ES članci sa WordPress/SEO paketom. |
| [suza-social-design](skills/suza-social-design/SKILL.md) | Canva karuseli, DJ set video-karuseli, Reels, captioni, izvozi i odobrene društvene objave. |
| [suza-events](skills/suza-events/SKILL.md) | Event planiranje, booking, hospitality, produkcija, kamp, promocija, karte, šankovi i završni obračun. |
| [suza-web-studio](skills/suza-web-studio/SKILL.md) | Website 3.0, interni Studio, kod, CMS, hosting, arhive i jezička integracija. |

## Lokalno korišćenje

Potrebni su Git i pristup privatnom repozitorijumu. Za rad sa sadržajem potrebni su i odgovarajući nalozi i pristupi servisima koje zadatak koristi.

```bash
git clone https://github.com/lukagrozd/suza-skills.git
cd suza-skills
```

Otvori preuzeti folder kao projekat u Codexu. [AGENTS.md](AGENTS.md) upućuje na lokalne skillove i njihova zajednička pravila. Ovaj način rada ne zahteva kopiranje pojedinačnih skillova u globalni folder.

Zadrži ceo paket zajedno: specijalizovani skillovi koriste relativne linkove prema zajedničkoj osnovi. Ako Codexu eksplicitno navodiš skill, možeš navesti njegovu putanju, na primer `skills/suza-events/SKILL.md`.

Primeri zahteva:

- „Pripremi SoundCloud opise za ovu Tales epizodu. Materijali su u priloženom briefu.”
- „Pripremi promo paket za ovo izdanje, bez slanja.”
- „Završi content za ovu vest; WordPress neka ostane draft.”
- „Proveri plan događaja i izdvoji blokade i sledeće korake.”
- „Usaglasi event obračun i odvoji gotovinu, robu i potraživanja.”

## Izvori, pristupi i statusi

Google Sheets i Drive ostaju operativni izvori podataka i fajlova. Skill opisuje postupak i format; ne daje automatski pristup tabelama, Canvi, WordPressu, mejlu ili drugim servisima. Svaki član povezuje svoj nalog i koristi dodeljena ovlašćenja.

U repozitorijumu se nalaze reference i asseti potrebni za postupke. Pojedini istorijski dosijei, audio fajlovi, izvorni kod sajta i dokazi objava ostaju u radnom projektu ili Drive-u. Njihovo odsustvo nije dokaz da posao nikada nije urađen; za konkretan nastavak treba pronaći aktuelni izvor.

Event reference potiču iz operativnih i finansijskih tabela za Turiju 2022. i Avanturiju 2023. Sačuvane su struktura i granice pregleda. Stare cene, raspoloživost, zaduženja i dogovori nisu potvrde za novo izdanje, niti su istorijski finansijski rezultati ovim paketom auditovani.

Pripremljeno, odobreno, sačuvano, poslato i objavljeno imaju različita značenja. Konkretni nalog i postojeća ovlašćenja određuju koje akcije treba izvršiti. „Završi content” prati definiciju iz zajedničkog skilla, uključujući dogovoreni WordPress status i povezane kanale.

## Struktura i održavanje

| Lokacija | Sadržaj |
| --- | --- |
| `AGENTS.md` | Izbor lokalnog skilla za zadatak. |
| `skills/<naziv>/SKILL.md` | Ulaz, postupak, isporuka i reference određene oblasti. |
| `skills/<naziv>/agents/openai.yaml` | Naziv, opis i primer pozivanja skilla. |
| `skills/progresivna-suza/references/` | Zajednička pravila, ton, formati, primeri i datirani kontekst. |
| `skills/progresivna-suza/assets/` | Zajednički odobreni vizuelni i drugi asseti. |
| `skills/suza-events/references/` | Event izvori, operativni postupak i finansije. |

Zajedničko pravilo menjaj na jednom mestu, u odgovarajućoj referenci. Specifičan postupak menjaj u njegovoj oblasti. Zabeleži datum i izvor nove potvrđene odluke; predlog nije usvojeno pravilo. Aktuelne statuse čuvaj u dosijeu konkretnog posla. Privatne liste, vaučer kodove i pristupne podatke čuvaj u odgovarajućim operativnim izvorima.

## Provera i ažuriranje

Za proveru je potreban Python 3. Validator koristi PyYAML ako je dostupan, a inače Ruby sa standardnom YAML bibliotekom.

Iz korena repozitorijuma pokreni:

```bash
python3 skills/progresivna-suza/scripts/validate_skills.py
```

Provera obuhvata sedam skillova, njihove YAML metapodatke i lokalne linkove prema fajlovima i odeljcima. Ne potvrđuje pristup servisima, kvalitet konkretnog copy-ja ili izvršenu objavu. Pre čuvanja promene proveri i njeno ponašanje na odgovarajućem zadatku.

Pre novog rada preuzmi poslednju verziju kada nemaš nezabeleženih lokalnih izmena:

```bash
git pull --ff-only
```

Posle izmene i uspešne provere pregledaj promene, pa ih zabeleži i pošalji:

```bash
git diff -- AGENTS.md README.md skills/
git add AGENTS.md README.md skills/
git diff --cached --stat
git commit -m "Update Suza skills"
git push
```

Dodaj samo fajlove koji pripadaju paketu skillova. Ako imaš lokalne izmene ili Git prijavi konflikt, prvo usaglasi konkretne izmene; nemoj ih prepisivati prinudnim push-om. Za paralelan timski rad koristi zasebnu granu i pull request.

Ostali članovi preuzimaju novu verziju pomoću `git pull --ff-only`. Promene napravljene u zasebno instaliranoj ChatGPT kopiji skilla nisu automatski promena ovog repozitorijuma, kao što ni lokalni commit nije automatska izmena te instalirane kopije.
