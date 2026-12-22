---
title: ""
template: mm-aktorer
version: 1.0.0
label: "Aktører (hvem)"
description: "Aktørboksen i Mellings metode: hvem påvirker og påvirkes av domenet."
not_for: "Hva aktørene vil oppnå (mm-mal), definisjon av begrep (mm-begrep), roller i en prosess (mm-hendelser)."
agents: [mm-agent-melling]
guidance: guidance-mm.md
mode: freeform
facilitation_order: [domenet, aktører, åpne-spørsmål, utenfor-scope, aktørkart]
status: draft
created: ""
updated: ""
view: never
---

<!-- purpose: Fastslår hvem som påvirker domenet (premissgivere) og hvem som påvirkes av det (mottakere), og hvilke aktører som analyseres videre, så Sally kan vite hvem hun designer for, Winston kan vite hvilke organisasjoner og eksterne systemer løsningen må forholde seg til, og Mål/hensikt kan knytte hvert mål til en AK-id. -->

<!-- stance:
  - Folk nevner kundene og glemmer premissgiverne. Press på myndigheter, eiere, konkurrenter, bransjeorganisasjoner og bransjestandarder, og på eksterne systemer som allerede gir føringer.
  - Spør om påvirkningen, ikke bare navnet: en aktør uten en setning om hvordan den påvirker eller påvirkes, er ikke ferdig.
  - Hold aktørene på nivået domenet driver med: en rolle eller organisasjon, ikke en navngitt person eller en brukerkonto.
-->

<!-- inputs: Hvilket domene som analyseres, når ingen boks sier det fra før. De andre boksene viser hvilke AK-id-er som alt er i bruk, og aktører de nevner som mangler her. -->

<!-- opening: Når `aktorer.md` er ny: be om domenet i én setning og en fri opplisting av alle som har noe å si om det eller merker det, uten sortering. Når den finnes: spør hva som har endret seg, og nevn aktører andre bokser bruker som mangler her. -->

<!-- writing:
  - Hver aktør er én punktlinje med fet id og kortnavn, deretter type (person, organisasjon, eksternt system), rolle (premissgiver, mottaker, begge) og én til to setninger om hvordan den påvirker eller påvirkes. Én liste for alle; rollen skiller premissgivere fra mottakere.
  - Ingen mål her: det aktøren vil oppnå, merkes `[NYTT MÅL: …]`.
-->

<!-- done when: En leser som ikke var med kan si, for hver aktør i scope, hva slags aktør det er, om den gir premisser eller mottar, og hvordan; og kan se hvilke aktører som bevisst er parkert. Hver AK-id som brukes i andre bokser finnes her eller under Utenfor scope. -->

<!-- next: Tilby Mål/hensikt for aktørene som er nye eller uten mål. -->

# {title}

## Domenet
<!-- Én til tre setninger: hva domenet driver med og hvor grensen går, slik at «inne» og «ute» er klart. Hent fra andre bokser når det står der; press bare når grensen er uklar nok til at en aktør kan havne begge steder. -->

## Aktører
<!-- Alle aktører i scope med AK-id, etter `writing`. Gå gjennom premissgiverne og mottakerne metoden nevner, og spør om hver kategori som mangler: finnes de ikke, eller er de glemt? Et eksternt system er en aktør bare når domenet må forholde seg til det; ønsker om ny systemstøtte parkeres til Systemstøtte. Done when hver aktør har type, rolle og påvirkning. -->

## Aktørkart
<!-- built: diagram: Mermaid flowchart med domenet i midten, premissgivere med piler inn og mottakere med piler ut, merket med AK-id og kortnavn. Bare aktører fra `## Aktører`. -->

## Åpne spørsmål
<!-- optional. Uavklarte aktører eller roller med hvem som kan avklare dem. Fjernes når tomt. -->

## Utenfor scope
<!-- Aktører som bevisst er parkert. -->
