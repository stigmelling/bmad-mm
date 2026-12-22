---
title: ""
template: mm-mal
version: 1.0.1
label: "Mål/hensikt (hvorfor)"
description: "Mellings metode: hva hver aktør vil oppnå i domenet, og hvordan det måles."
not_for: "Aktørene selv (mm-aktorer), regler for å nå målene (mm-regler), funksjonalitet (mm-systemstotte)."
agents: [mm-agent-melling]
guidance: guidance-mm.md
mode: freeform
facilitation_order: [mål-per-aktør, overlapp-og-konflikter, åpne-spørsmål, utenfor-scope, dekning-per-aktør]
status: draft
created: ""
updated: ""
view: never
---

<!-- purpose: Taket i servietten: hva som er viktig for hver aktør i domenet og hvordan vi ser at det er nådd. Sally og Winston prioriterer og avgrenser ut fra målene uten å ha vært med i samtalen; Regler (RP-) og Systemstøtte (SC-) må kunne vise til et MH-id, og Melling sjekker at ingen regel eller funksjon står uten mål over seg. Dokumentet er levende og oppdateres mange ganger. -->

<!-- stance:
  - Press på bredde før dybde: for hver runde, spør hvem som påvirkes som ikke er nevnt ennå, og gå gjennom aktørene i aktorer.md én for én. Prosjektets egen hensikt er sjelden mangelen; de stille aktørene er det.
  - Et mål som beskriver en funksjon, en skjerm eller et system («de vil ha en app») er ikke et mål. Spør hva aktøren da oppnår, til svaret er noe aktøren ville sagt selv.
  - Let aktivt etter motstrid mellom aktører; folk glatter dem ut. Skriv dem ned, ikke løs dem her.
  - Spør «hvorfor?» om hvert mål. Er svaret et annet mål her, er det første en regel for å nå det: merk det `[NY REGEL: … (tjener MH-x)]` i stedet for å gi det MH-id. Rollene som bare jobber for andres mål, får «dekket av MH-x» i dekningen, ikke egne mål.
-->

<!-- inputs: aktorer.md gir AK-id-ene, altså eieren av hvert mål; regler.md, hendelser.md og systemstotte.md kan forutsette mål som mangler her. Fra brukeren: hva hver aktør vil oppnå i dette domenet, og hvordan de selv ville sett at det er nådd. Ved oppdatering: hva som er endret siden sist, og hvorfor. -->

<!-- opening: Nevn aktørene fra aktorer.md og be om en fri gjennomgang av hva hver av dem bryr seg om, også de som ikke er prosjektets oppdragsgiver. Finnes ikke aktorer.md, si at Aktører bør komme først, og ta imot målene med foreløpige aktørnavn merket `[NY AKTØR: …]`. -->

<!-- writing:
  - Hvert mål: `- **MH-n — <kortnavn>** (eier: AK-x <navn>): ` hva aktøren vil oppnå, så en linje `Kriterium:` med hvordan måloppnåelse vises. Kriteriet står i målet, så ett MH-id gir både mål og mål-test. Flere mål per aktør er normalt.
  - Mål skrives fra aktørens ståsted og uten løsning: ingen funksjoner, skjermer, systemer eller teknologi.
  - Ved oppdatering: endre teksten i et mål heller enn å lage nytt id når meningen er den samme; et mål som får ny mening, får nytt id.
-->

<!-- done when: Hver aktør i aktorer.md har minst ett mål eller en grunn i Dekning per aktør, hvert mål har eier og kriterium, kjente overlapp og konflikter står eksplisitt, og Winston kan peke på hvilket mål en foreslått regel eller funksjon tjener uten å spørre. -->

<!-- next: Tilby Regler og beste praksis (mm-regler) for målene som er satt, og nevn konflikter som må avgjøres der. -->

# {title}

## Mål per aktør
<!-- Én `###` per aktør (`AK-x — <kortnavn>`, rekkefølge som aktorer.md) med MH-målene under. Kriterium: et tall er best, en merket hypotese holder, «bedre» alene gjør det ikke. Aktører med lite innvirkning: ett mål i én linje. -->

## Overlapp og konflikter
<!-- Mål som trekker samme vei på tvers av aktører, og mål som står i motstrid. Tabell med målene (id og navn), type (overlapp eller konflikt) og en linje om hva som kolliderer eller deles. Spør direkte etter motstrid mellom eier/kunde, ansatte/ledelse og myndighet/virksomhet når de finnes i aktorer.md. Avgjør ikke konflikter her; skriv hvem som må avgjøre, og la Regler ta hvordan de håndteres. Tomt er lov, men må sies. -->

## Dekning per aktør
<!-- built: Tabell fra aktør til mål, begge med id og navn; en aktør uten mål får en grunn (utenfor scope, ukjent, ikke spurt ennå). -->

## Åpne spørsmål
<!-- optional. Det som må avklares med aktører som ikke var til stede, og kriterier som venter på tall. Hvert spørsmål viser til MH- eller AK-id-et det gjelder. -->

## Utenfor scope
<!-- Mål som bevisst er parkert. Parker heller enn å slette: et parkert mål forklarer senere hvorfor en regel eller funksjon mangler. -->
