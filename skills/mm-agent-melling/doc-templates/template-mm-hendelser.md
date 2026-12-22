---
title: ""
template: mm-hendelser
version: 1.1.1
label: "Hendelser og prosess"
description: "Boksen Hendelser og prosess (når) i Mellings metode: faser, hendelser, livssykluser."
not_for: "Regler som tjener et mål (`mm-regler`); definisjon av begrep (`mm-begrep`); systemstøtte og scenarier (`mm-systemstotte`)."
agents: [mm-agent-melling]
mode: freeform
facilitation_order: [faser-og-delprosesser, hendelser, livssykluser, integritetsregler, utenfor-scope]
guidance: guidance-mm.md
status: draft
created: ""
updated: ""
view: never
---

<!-- purpose: Beskriver når ting skjer i domenet og hvordan det håndteres, slik at Sally kan tegne flyten for aktørene og Winston kan modellere tilstander og hendelser uten å ha vært med i samtalen, og Melling kan følge tråden fra begrep og regler til systemstøtte. -->

<!-- stance:
  - Utfordre begrepsmodellen med tid: spør hva et aggregat er når det opprettes, hva som kommer til senere, når det skifter karakter, og hva som skjer når noe går galt. Et begrep som skifter karakter underveis (en vag plan som blir instruks) kan være to begrep; merk det `[NYTT BEGREP: …]`, ikke løs det her.
  - Foreslå det engelske navnet på hver hendelse selv og la brukeren bekrefte; det blir navnet på domenehendelsen i koden og i kontraktene mellom modulene.
  - Standardflyten kommer lett; press på avvikene: kansellering, feil, forsinkelse, delvis utført, gjenåpning. Det er avvikene Sally og Winston ellers gjetter.
-->

<!-- opening: Hvilke faser domenet går gjennom fra start til slutt, sett fra den sentrale aktøren, og hvilke aggregater i begrep.md som endrer tilstand underveis. -->

<!-- inputs: Aggregatene og entitetene i begrep.md er listen over livssykluser som skal dekkes; aktorer.md og regler.md gir AK- og RP-id-ene postene viser til. Bare brukeren vet hva som faktisk skjer når noe avviker fra planen. -->

<!-- done when: Hver hendelse har et unikt engelsk navn; hver fase har sine delprosesser og aktiviteter med ansvarlig aktør; hvert aggregat og hver entitet i begrep.md har en livssyklus med opprettelse, tilstander, triggere, terminering og minst ett avvik, eller en grunn til at den mangler; og Winston kan lese tilstandsmodellen og Sally flyten uten å spørre noen. -->

<!-- writing:
  - Faser, delprosesser, hendelser og livssykluser deler én HE-serie, så regler.md og systemstotte.md kan vise til hvilken som helst av dem.
  - Hver post viser til aktøren som utløser eller utfører (AK-), begrepene den berører (BG-) og eventuelle regler (RP-); bruk id og navn slik de står i de andre boksene, ikke nye navn.
  - Hendelsene er én tabell med kolonnene `| ID | Hendelse | Engelsk | Utløser | Aktør | Begrep | Delprosess |`. Engelsk er den engelske termen for begrepet hendelsen gjelder, i PascalCase, fulgt av verbet i perfektum (`CompetitorStarted`, `StartListLocked`), og navnet er unikt; bruk engelsk term fra begrep.md, aldri en ny oversettelse av et begrep. Faser og delprosesser har ikke engelsk navn.
  - Et dokument fra før 1.1.0 uten kolonnen Engelsk får den ved første oppdatering, med navn foreslått etter regelen over og bekreftet av brukeren.
  - Fasene som Mermaid flowchart, hver livssyklus som Mermaid stateDiagram-v2 med overgangene merket med hendelsens HE-id.
-->

# {title}

## Faser og delprosesser
<!-- Fasene domenet går gjennom, i rekkefølge, hver med sine delprosesser og under hver delprosess aktivitetene som linjer med ansvarlig aktør. Start med diagrammet over fasene, så listen. Press når en delprosess ikke har en aktør, eller når en fase bare finnes fordi dagens system er bygget slik. Done when en leser kan gå fra første til siste fase og vite hvem som gjør hva. -->

## Hendelser
<!-- Det som skjer og må håndteres: hva aktørene gjør, og tilstandsendringer i sentrale begrep. Per hendelse: engelsk navn, hva som utløser den, hvilken aktør, hvilke begrep den endrer, og i hvilken delprosess den hører hjemme. Spør etter hendelser utenfra (en aktør gjør noe, tiden går ut) like mye som de innenfra. -->

## Livssykluser
<!-- Én underseksjon per aggregat og entitet fra begrep.md: opprettelse, tilstander, triggere, terminering og avvik i ett diagram; et aggregat uten livssyklus får en linje om hvorfor. -->

## Integritetsregler
<!-- include when: delprosesser har regler som må holde for at prosessen skal henge sammen, men som ikke kan knyttes til et mål. Per regel: delprosessen (HE-) den gjelder, og RP-id når den allerede står i regler.md; en ny regel merkes `[NY REGEL: …]` og blir ikke definert som RP- her. Spør hva som ikke må skje i delprosessen, for eksempel å utføre noe som ikke er godkjent. -->

## Utenfor scope
<!-- Faser, hendelser, delprosesser og livssykluser som bevisst er parkert. -->
