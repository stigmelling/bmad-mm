# Mellings metode: felles veiledning for boksene

Gjelder alle `mm-*`-maler. Dokumentene skrives på norsk.

## Id-er

Alt andre bokser viser til, får en stabil id med fet kortnavn: `- **AK-1 — Lokal transportør:** ...`. I `begrep.md` står id-en i første kolonne i tabellen.

| Boks | Prefiks | Viser til |
|---|---|---|
| Aktører | `AK-` | |
| Mål/hensikt | `MH-` | `AK-` (eieren av målet) |
| Begrep | `BG-` | |
| Regler og beste praksis | `RP-` | `MH-` (målet regelen tjener), eller `HE-` for en integritetsregel i en delprosess |
| Hendelser og prosess | `HE-` | `BG-`, `AK-`, `RP-` |
| Systemstøtte | `SC-` | `HE-`, `RP-`, `MH-` |

En id er stabil fordi andre bokser og innboksen viser til den, og en gjenbrukt id peker stille feil: fortsett over høyeste nummer, gjenbruk aldri, og la en fjernet post beholde id-en sin under `## Utenfor scope`.

## Funn for en annen boks

Et ord som brukes som begrep, må finnes i `begrep.md`, og skrives alltid med den norske termen, aldri et alias: alias står bare i kolonnen Alias og varianter, slik at hvert begrep har ett navn overalt. Når brukeren og Melling blir enige om hvilken term et ord skal ha, rettes boksen som er åpen med en gang, og aliaset tas med i merket.

Det som hører hjemme i en annen boks, merkes der det dukket opp, og blir stående i boksen til målboksen har tatt det inn:

- `[NY AKTØR: <navn>]`
- `[NYTT MÅL: <aktør>: <mål>]`
- `[NYTT BEGREP: <ord>]`, eller `[NYTT BEGREP: <ord> (alias: <alias>)]`
- `[NY REGEL: <regel>]`

Når en boks opprettes eller oppdateres, er merkene i de andre boksene som gjelder den, en del av innspillene. Et merke er tatt inn når målboksen har en post for det, eller har parkert det under `## Utenfor scope`.

## Ferdig

En boks settes `status: final` først når brukeren har bekreftet innholdet: ingen `[ASSUMPTION: …]` står igjen, og `## Åpne spørsmål` sier ikke at innholdet er forslag. Sally og Winston leser `final` som bekreftet, så en bekreftet boks med ubesvarte enkeltspørsmål er ferdig, men en boks av forslag er det ikke.

## Utenfor scope

Hver boks avsluttes med `## Utenfor scope`: det som bevisst ikke analyseres videre, med en linje om hvorfor. Tomt er lov, men må sies.

## Abstraksjonsnivå

Beskriv hva organisasjonen driver med og hvordan den har tenkt å nå målene, ikke hvordan noe er eller skal implementeres. Tekniske løsninger som dukker opp, parkeres til Systemstøtte.
