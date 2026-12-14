# PV Oplevering op de iPad – instructie

App: https://ldehauwe.github.io/pv-oplevering/

## Wat het is
Een web-app die je op de iPad als icoon op het beginscherm zet. Ze werkt ook zonder internet op de werf. Alles (gegevens, opmerkingen, foto's, handtekeningen) blijft lokaal op de iPad tot je de PDF bewaart.

**Werkwijze op de werf**
1. **Nieuwe oplevering** → gegevens, kopers, meterstanden en sleutels invullen.
2. **+ Opmerking toevoegen** per gebrek: lokaal kiezen (of zelf typen), wie herstelt, omschrijving, eventueel foto's (camera of fotobibliotheek).
3. Algemene opmerkingen en besluit (aanvaard met/zonder opmerkingen of geweigerd).
4. **Vergrendel en onderteken**: het PV is dan bevroren. Koper(s), aannemer (en architect als ingevuld) tekenen met de Apple Pencil. Wijzig je nadien nog iets via *Ontgrendelen*, dan worden alle handtekeningen gewist. Zo kan niemand achteraf tekst wijzigen onder een handtekening.
   Tip: vink *Enkel Apple Pencil* aan, dan geeft een handpalm op het scherm geen strepen.
5. **PDF maken en bewaren** → **Bewaar / deel** → kies **PV naar iCloud** (de opdracht hieronder). De PDF staat dan in iCloud Drive › Opleveringen.

Bestandsnaam: `PV_VO_Breendonk_A.1.2_2026-12-14.pdf` (VO = voorlopige, DO = definitieve oplevering).
Met **Kopie** in de dossierlijst maak je van een voorlopige oplevering meteen een definitieve, met dezelfde opmerkingen om af te vinken.

## Eenmalig instellen
**1. App op het beginscherm zetten**
Open de link van de app in **Safari** → deelknop → **Zet op beginscherm**. Open de app daarna één keer met internet, dan werkt ze voortaan ook offline.
Via **Instellingen** in de app vul je één keer je firmanaam, vertegenwoordiger, logo, lijst met lokalen en de verklaring boven de handtekeningen in.

**2. Opdracht „PV naar iCloud” maken (app Opdrachten / Shortcuts)**
1. Open **Opdrachten** → **+** (nieuwe opdracht) → noem hem **PV naar iCloud**.
2. Tik op het info-icoon (ⓘ) → zet **Toon in deelmenu** aan. Kies bij *Ontvang* alleen **PDF's** (of *Bestanden*).
3. Voeg de actie **Bewaar bestand** toe (*Save File*). Invoer = *Invoer opdracht*.
4. Klap de actie open: zet **Vraag waar te bewaren** **uit** en kies als map **iCloud Drive › Opleveringen** (maak die map eerst aan in Bestanden). Laat *Overschrijf* uit, zodat een bestaand PV nooit vervangen wordt.
5. Optioneel: voeg **Toon melding** toe met de tekst „PV bewaard in iCloud”.

## Eerlijk over „automatisch”
Een web-app mag op iOS niet zelf, zonder één tik van de gebruiker, bestanden naar iCloud Drive schrijven. Dat laat Apple niet toe. Het snelste wat kan is wat hierboven staat: **Bewaar / deel → PV naar iCloud**, dus twee tikken, en altijd in dezelfde map met een vaste bestandsnaam. Zonder de opdracht gaat het ook: **Bewaar in Bestanden → iCloud Drive → Opleveringen**.
Een écht volautomatische upload kan alleen met een eigen App Store/TestFlight-app of een server-koppeling (bv. naar Google Drive/OneDrive). Dat is een groter project.

## Goed om te weten
- De dossiers blijven op de iPad. Wis oude dossiers gerust; de PDF's in iCloud blijven bestaan.
- Wist iemand de websitegegevens van Safari, dan zijn de *niet-bewaarde* dossiers weg. Maak dus altijd de PDF.
- Elke handtekening krijgt een tijdstip in de PDF. Elke pagina behalve de laatste heeft vakjes om te parafen.
- De standaardverklaring boven de handtekeningen is een neutrale tekst. Laat die best eens nalezen door jullie jurist (Wet Breyne / jullie verkoopsovereenkomst) en pas ze aan via Instellingen.
