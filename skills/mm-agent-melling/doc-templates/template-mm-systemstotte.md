---
title: ""
template: mm-systemstotte
version: 1.1.1
label: "Systemstøtte (scenarier)"
description: "Systemstøtte-boksen: hvordan aggregater og entiteter oppstår i systemet, og scenarier som spilles gjennom for å finne hull i de andre boksene."
not_for: "Selve spesifikasjonen av systemet (PRD, UX, arkitektur via SDD med Sally og Winston); mockups (bmad-agent-ux-designer); prosessbeskrivelser (mm-hendelser)."
agents: [mm-agent-melling]
guidance: guidance-mm.md
mode: freeform
facilitation_order: [opprinnelse, scenarier, hull, rød-tråd, utenfor-scope]
view: never
status: draft
created: ""
updated: ""
---

<!-- purpose: Et levende dokument med scenarier (SC-id) som spilles gjennom mot de andre boksene, så Sally og Winston ser flyten og den røde tråden fra funksjonalitet opp til aktørenes mål, og Melling ser hvilke hull scenariene avdekket. Det spesifiserer ikke systemet; det tester analysen. -->

<!-- inputs: Aktører, mål, begrep, regler og hendelser er det scenariene prøves mot, så hvert steg kan vise til id-ene der. Fra brukeren: hvilke scenarier som skal spilles gjennom nå, og lenker til mockups Sally har laget, når de finnes. -->

<!-- opening: Si hvilke bokser som finnes og hvilke hendelser eller prosesser (HE-id) som ennå ikke har noe scenario, og spør hvilken situasjon brukeren vil spille gjennom først: hvem gjør hva, utløst av hva, for å nå hvilket mål. -->

<!-- stance:
  - Scenariet er et verktøy for å finne hull, ikke et mål i seg selv: hver gang et steg bruker en aktør, et begrep, en regel eller en hendelse boksene ikke har, stopp og noter hullet før du går videre.
  - Standardflyten først, så unntakene; press på unntaket brukeren helst vil hoppe over.
  - Spør for hvert aggregat og hver entitet i begrep.md hvordan den oppstår i systemet: hentes den fra et eksternt system, registreres den av en aktør, lages den av en hendelse (som en trekning), eller beregnes den fra noe annet? Følg opp hvem som eier sannheten når den finnes flere steder, og hva som skjer når kilden endrer seg etter at den er hentet. Det er her integrasjoner, dobbeltregistrering og konflikter mellom kilder blir synlige.
  - Skjermbilder, felter, teknologi og løsningsvalg hører til SDD; når samtalen glir dit, noter det som innspill til Sally eller Winston og løft blikket tilbake til flyten.
-->

<!-- done when: Hvert aggregat og hver entitet i begrep.md har en rad i Opprinnelse eller en grunn til at den mangler; hvert scenario kan følges av en leser som ikke var med, fra utløser til utfall, med id-er til hendelsene, reglene og målene det berører; hvert hull har en målboks; og Melling kan se av rød tråd-tabellen hvilke HE- og MH-id-er som ikke er spilt gjennom. -->

<!-- writing:
  - Hovedflyten i hvert scenario er ett Mermaid-sekvensdiagram, med aktører fra aktorer.md som deltakere og begreper fra begrep.md i meldingene; et lite flowchart brukes bare for små valg inne i scenariet. Prosa er bare de få linjene diagrammet ikke kan bære.
  - En variant eller et unntak med eget forløp blir et eget scenario med egen SC-id, ikke en gren i diagrammet.
  - Ingen skjermbildebeskrivelser, felter, API-er eller arkitektur; mockups lenkes, de beskrives ikke.
-->

<!-- next: Tilby å la Sally lage mockups for scenarier som mangler dem. Når hull peker mot flere bokser, foreslå RT. -->

# {title}

## Opprinnelse
<!-- En tabell med én rad per aggregat og entitet fra begrep.md (BG-id og norsk term): hvordan den oppstår (hentes fra, registreres av, lages av hendelse, beregnes fra; gjerne flere veier), kilden (AK-id for aktør eller eksternt system, HE-id for hendelsen), hvem som eier sannheten når den finnes flere steder, og hva som skjer når kilden endrer seg etter at den er hentet. Hold det på prinsippnivå: hvilket system og hvilken vei, ikke API-kall eller felter. Hver oppståelsesvei bør spilles gjennom av et scenario; en vei uten scenario eller med uklar eier er et hull. Done when hvert aggregat og hver entitet har en rad eller en linje om hvorfor den ikke oppstår i systemet (for eksempel fordi den bare leses fra et annet system). -->

## Scenarier
<!-- Ett `###`-avsnitt per scenario, med overskriften `### SC-n — <kortnavn>`; ikke gjenta id og kortnavn som første linje under den. For hvert: utløser og aktør (AK-id), hendelser og prosesser det spiller gjennom (HE-id), regler det griper inn i (RP-id), og mål det påvirker (MH-id), med en linje om hvordan; så diagrammet; så lenke til Sallys mockup når den finnes (et scenario uten mockup er ferdig); så hullene det avdekket, kort, med henvisning til Hull.
Gå steg for steg gjennom flyten med brukeren. Et scenario som ikke kan knyttes til noe mål, er et funn i seg selv: spør hvem som trenger det, og parker det hvis ingen gjør det.
Done when hvert scenario har utløser, utfall, diagram og minst én HE- og én MH-id, eller et hull som sier hvorfor den mangler. -->

## Hull
<!-- built. Alle hull scenariene avdekket, ett per linje: scenarioets SC-id, hva som mangler eller ikke stemmer, og målboksen (aktorer, mal, begrep, regler, hendelser) det hører hjemme i. Et ord som mangler i begrep.md er et hull, ikke bare en `[NYTT BEGREP: …]`-merking. Skriv ikke løsningen inn i målboksen; dette er funn for innboksen. Seksjonen viser bare åpne hull: når hullet er lukket i innboksen, fjernes linjen her, fordi innboksen beholder historikken. -->

## Rød tråd
<!-- built. En tabell med én rad per SC-id og kolonner for HE-, RP-, MH- og AK-postene den berører, med id og navn, så leseren kan følge tråden fra funksjonalitet opp til mål. Under tabellen: HE- og MH-id-er i scope som ikke er dekket av noe scenario, og oppståelsesveier i Opprinnelse uten scenario. Bygg den fra Scenarier og de andre boksene, ikke fra hukommelsen. -->

## Utenfor scope
<!-- Scenarier som bevisst ikke spilles gjennom, med SC-id beholdt. -->
