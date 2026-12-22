---
title: ""
template: mm-begrep
version: 1.2.2
label: "Begrep (hva)"
description: "Begrepsboksen i Mellings metode: definerte og klassifiserte domenebegrep med norsk og engelsk term og alias."
not_for: "Aktører, mål, regler, hendelser eller systemstøtte (de andre `mm-*`-malene); datamodell eller API-design (Winston)."
agents: [mm-agent-melling]
guidance: guidance-mm.md
mode: freeform
facilitation_order: [ord-med-flere-betydninger, aggregater, entiteter, verdiobjekter, domenebegrep, åpne-spørsmål, utenfor-scope, klassediagram]
status: draft
created: ""
updated: ""
view: never
---

<!-- purpose: Begrepsboksen er den ene veggen i servietten: én definisjon per ord domenet bruker, klassifisert etter DDD. Sally og Winston slår opp her når et ord dukker opp i en annen boks, og Winston bygger systemets aggregater, entiteter og verdiobjekter direkte på dem, med den engelske termen som navn i koden; Melling sjekker at alle andre bokser bare bruker ord som står her. Dokumentet oppdateres mange ganger. -->

<!-- stance:
  - Hver gang et ord brukes, spør hva det betyr for akkurat denne aktøren i akkurat dette leddet. Ordre, produkt og kunde er de typiske fellene: når to ledd mener ulike ting, del ordet i to begrep i stedet for å strekke én definisjon over begge.
  - Les begrep ut av kildene (andre bokser, API-er, skjemaer), og la brukeren bekrefte eller rette; ikke be brukeren finne på definisjoner fra blankt ark.
  - Press på klassifiseringen bare der den avgjør hva Winston bygger: aggregatgrenser og om noe har identitet. Domenebegrep kan nøye seg med én linje.
  - Foreslå den engelske termen selv og la brukeren bekrefte; den blir navnet i koden, så velg ordet en utvikler ville kjent igjen i domenet, ikke en ordrett oversettelse. Samle alias aktivt: hva kaller andre aktører, gamle systemer og API-er det samme?
-->

<!-- opening: Ved ny boks: hvilke ord folk i domenet bruker oftest når de snakker om jobben, hvilke ord de krangler om eller bruker ulikt, og om det finnes API-er, skjemaer eller rapporter å lese begrepene ut av. Ved oppdatering: gå rett til nye begrep fra innspillene. -->

<!-- inputs:
  - De andre boksene: ordene de bruker som begrep, og alle `[NYTT BEGREP: …]`-merker, er det som må få en BG-post.
  - Godkjente funn fra innboksen som gjelder Begrep, når Melling sender dem.
  - API-spesifikasjoner, skjemaer eller datamodeller brukeren kan peke på; spør etter dem, men behandle dem som kilde til ord, ikke som fasit for modellen.
-->

<!-- done when: Hvert ord som brukes som begrep i de andre boksene, og hvert `[NYTT BEGREP: …]`-merke, har en BG-post (som norsk term eller alias) eller er parkert; hver BG-post har en engelsk term ingen annen post bruker; hvert ord med flere betydninger er delt eller bekreftet entydig; alle aggregater og entiteter står i klassediagrammet; og Winston kan se hvilke begrep som hører til hvilket aggregat uten å spørre. -->

<!-- writing:
  - Aggregater, Entiteter, Verdiobjekter og Domenebegrep er hver én tabell med kolonnene `| ID | Norsk | Engelsk | Alias og varianter | Definisjon | Merknad |`. Norsk er hovedtermen de andre boksene skriver. Engelsk er termen i entall slik koden skal bruke den, og er unik i dokumentet. Alias og varianter er synonymer, forkortelser, gamle navn og navn fra systemer eller API-er, på begge språk, kommaseparert. Verdiene et begrep kan ha (nærløp og kretsløp for et løpsnivå, OK og Disket for en resultatstatus) er ikke alias: de står i definisjonen. Definisjon er én til to setninger i domenets ord. Merknad tar aggregat- eller entitetstilhørighet (`Hører til BG-1 Sak`), `Kilde:` (aktør med id og navn, boks eller API) og `Ikke forveksle med:` (begrep med id og navn).
  - Et alias som peker på mer enn én post, er et ord med flere betydninger og føres der.
  - Et dokument fra før 1.1.0 med poster som punktliste gjøres om til tabeller ved første oppdatering, med samme id-er; manglende engelsk term foreslås og bekreftes.
  - Definisjoner sier hva tingen er i virksomheten. Ingen felt, datatyper, tabeller eller tilstander; tilstander og livssyklus hører til Hendelser.
  - Ved oppdatering: legg til og rett poster på plass; et begrep som bytter klassifisering, flyttes til riktig seksjon med samme id.
-->

# {title}

## Ord med flere betydninger
<!-- Ord som betyr ulike ting for ulike aktører eller i ulike ledd av verdikjeden. For hvert ord: ordet, betydningen i hvert ledd med AK-id, og hvilke BG-poster det er delt i, eller at det er bekreftet entydig. Start her når andre bokser bruker ordet, fordi en deling endrer resten av listen. Done when hvert ord brukeren eller kildene bruker ulikt, har en avgjørelse. -->

## Aggregater
<!-- BG-poster for aggregatene: helheter som må holdes konsistente og endres som én enhet. For hvert aggregat: roten, og hvilke entiteter og verdiobjekter (BG-id) som ligger innenfor grensen. Spør hva som må være riktig samtidig når noe endres, og hvem som eier endringen; der svaret er uklart, legg spørsmålet i Åpne spørsmål i stedet for å gjette en grense. -->

## Entiteter
<!-- BG-poster for ting med egen identitet som følges over tid, selv om egenskapene endres. Oppgi hvilket aggregat (BG-id) hver hører til. Test hvert kandidatbegrep: er to med like verdier fortsatt to forskjellige? Hvis ikke, er det et verdiobjekt. -->

## Verdiobjekter
<!-- BG-poster for begrep som defineres helt av verdiene sine og byttes ut i stedet for å endres. Oppgi hvilket aggregat eller hvilken entitet (BG-id) som bruker det. Én linje holder når ordet er selvforklarende i domenet. -->

## Domenebegrep
<!-- BG-poster for ord domenet bruker som ikke blir egne strukturer i systemet: roller, faser, kategorier, fagord. En linje hver. Press bare når ordet brukes ulikt; da hører det hjemme i Ord med flere betydninger. -->

## Klassediagram
<!-- built: diagram: Mermaid classDiagram med alle aggregater og entiteter fra seksjonene over, BG-id som klasse-id og både norsk og engelsk term som etikett (`Sak / CollectionCase`), relasjoner med navn og multiplisitet, og aggregatgrensene synlige (for eksempel med namespace per aggregat). Bare navn og relasjoner, ingen attributter; verdiobjekter står som tekst under aggregatet, ikke som klasser. Bare begrep og relasjoner som står i postene; en relasjon brukeren ikke har bekreftet, merkes i Åpne spørsmål. -->

## Åpne spørsmål
<!-- optional. Uavklarte aggregatgrenser, klassifiseringer og betydninger, hver med BG-id og hvem som kan svare. -->

## Utenfor scope
<!-- Begrep som bevisst er parkert. -->
