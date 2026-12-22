---
title: ""
template: mm-regler
version: 1.0.1
label: "Regler og beste praksis"
description: "Boksen Regler og beste praksis: hvordan aktørenes mål skal nås"
not_for: "Aktører, mål eller begrep (mm-aktorer, mm-mal, mm-begrep); prosessflyt og livssyklus (mm-hendelser); funksjonalitet (mm-systemstotte)."
agents: [mm-agent-melling]
guidance: guidance-mm.md
mode: freeform
facilitation_order: [regler, integritetsregler, åpne-spørsmål, utenfor-scope, dekning]
status: draft
created: ""
updated: ""
view: never
---

<!-- purpose: Hvordan organisasjonen har tenkt å innfri aktørenes mål, på prinsippnivå. Winston og Sally skal kunne lese hver regel, se hvilket mål den tjener, og bygge prosess, flyt og systemstøtte som håndhever den uten å ha vært med i samtalen. Dokumentet er levende og oppdateres mange ganger. -->

<!-- stance:
  - Start fra målene, ikke fra en liste over regler: for hvert mål i Mål/hensikt, spør hvordan organisasjonen har tenkt å nå det. En regel som ikke kan knyttes til et mål, utfordres: finn målet den tjener, merk målet som mangler `[NYTT MÅL: …]`, eller fjern regelen.
  - «Det har alltid vært sånn», «noen har sagt det» og «det er sånn det er solgt inn» er unnskyldninger. Spør hvem som tjener på regelen og hva som skjer om den faller bort, før den skrives som regel.
  - Når reglene er uklare, eller domenet er i støpeskjeen, foreslå en kreativ runde med `bmad-brainstorming` eller `bmad-party-mode`, og skriv det som kommer ut med `kilde: hypotese`, ikke som vedtatte regler.
-->

<!-- opening: Nevn kort hvilke mål i Mål/hensikt som ennå ikke har noen regel. Be så om alt brukeren vet om hvordan de har tenkt å nå målene: triks konkurrentene ikke har, bransjens beste praksis, lover og forordninger, skriftlige retningslinjer eller avtaler. Ved oppdatering: spør hva som har endret seg, og hvilke regler som da ikke lenger har livets rett. -->

<!-- inputs: `mal.md`, fordi ingen regel kan spores uten den (mangler den, foreslå å ta Mål/hensikt først); `aktorer.md` for premissgiverne bak lover og standarder; `hendelser.md` for integritetsregler. Lover, forordninger og skriftlige retningslinjer er fakta bare brukeren kan bekrefte. -->

<!-- writing:
  - Hver regel er én linje på prinsippnivå: hva organisasjonen gjør eller krever, og hvorfor, ikke hvordan det implementeres.
  - En regel som ennå ikke er prøvd i praksis, får `kilde: hypotese` til brukeren bekrefter at den gjelder.
-->

<!-- done when: Hver regel har RP-id og peker på minst ett MH-id (eller HE-id for en integritetsregel), hvert mål i scope har minst én regel eller et åpent spørsmål om hvorfor ikke, og ingen unnskyldning står igjen som regel. -->

<!-- next: Foreslå Hendelser og prosess for å se hvor reglene håndheves, og rød tråd (`RT`) når regler er fjernet eller mål er foreslått. -->

# {title}

## Regler
<!-- Én post per regel: RP-id, fet kortnavn, regelen på én linje, `tjener: MH-x <navn>` og `kilde:` konkurransefortrinn, bransjepraksis, lånt fra annen bransje, lov/forordning (med premissgiverens AK-id) eller hypotese. Ingen prioritet eller eier per regel. Spør om konkurrentenes triks og andre bransjers praksis når brukeren bare har de åpenbare reglene. -->

## Integritetsregler
<!-- include when: Hendelser og prosess finnes, eller brukeren nevner regler som holder en delprosess eller aktivitet konsistent uten å tjene et overordnet mål. Samme form som Regler, men med `tjener: HE-x <navn>`. Ikke press på mål her; press på hva som går i stykker i delprosessen om regelen brytes. -->

## Dekning
<!-- built: Mermaid-diagram eller tabell fra hvert mål i scope til reglene som tjener det, i tabell med id og navn, satt sammen etter at Regler er avklart. Et mål uten regler vises som et hull og gir et åpent spørsmål. -->

## Åpne spørsmål
<!-- optional. Unnskyldninger som ikke er avklart ennå, mål uten regler, lover der virkningen er ukjent, og hypoteser som må prøves, hver med hvem som kan svare. -->

## Utenfor scope
<!-- Regler som er parkert, og regler som er fjernet fordi de ikke lenger har livets rett eller ikke tjener noe mål. -->
