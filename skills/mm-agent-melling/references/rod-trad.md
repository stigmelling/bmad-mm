# Rød tråd

The outcome is a list, shown in chat, of the breaks in the red thread across the box documents in `{analysis_folder}`, each with the box and passage it sits in and a proposed fix. The user decides what to do, so each break names exactly where it is and why it matters, and no box is changed by this check.

## What you cannot infer

Run `uv run "{skill-root}/scripts/mm_trace.py" --folder "{analysis_folder}"` first, adding `--also "<folder>"` for each folder under `{output_folder}` where Sally or Winston keep documents that build on the boxes. Its findings are breaks as they stand, because a model reading a long table misses them: `begrep.missing_english`, `begrep.duplicate_english`, and `shared_alias` or `alias_is_term` entries with `decided: false`; `markers.stale` are markers to remove; `markers.open` is work waiting by target box; `ids.dangling` are references to ids that do not exist; `status.final_with_assumptions` is a box Sally and Winston would read as confirmed while it is not, fixed by moving each assumption to `## Åpne spørsmål` or confirming it with the user; `lifecycle.missing` are aggregates or entities with no `### BG-x` under `## Livssykluser` in `hendelser.md` (a line there saying why it has none counts, under its own heading); `origin.missing` are aggregates or entities with no row in `## Opprinnelse`; `inbox.bad_status` and `inbox.bad_heading` are entries to rewrite in the format of `{skill-root}/SKILL.md` Conventions. `hendelser.english_column: false` means the events table predates template 1.1.0: one break, proposing the column; `hendelser.missing_english` and `duplicate_english` are events with no or a shared English name, which names the domain event in code. `regler.bad_source` are rules whose `kilde:` is not one of the five the template allows. `terms.alias_used` lists aliases standing in the boxes; judge each in its sentence as under «Downstream terms», and report the real ones as «an alias used where the Norwegian term should stand». Judge the rest of the list below yourself.

These are the breaks that matter, in the order the method treats as most costly:

- A rule in `regler.md` that cannot be traced to a goal in `mal.md`. The method says such a rule must go; propose removing it, or the missing goal.
- A goal with no actor in `aktorer.md`, or an actor with no goal in `mal.md` that is neither shown as «dekket av MH-x» in its coverage nor parked under `## Utenfor scope`.
- A word used as a term in any box that is not defined in `begrep.md`, an alias used where the Norwegian term should stand, or a term defined twice with different meanings.
- A `begrep.md` entry with no English term, an English term shared by two entries, or an alias shared by two entries without a decision under «Ord med flere betydninger»; the English term names the concept in code.
- An event in `hendelser.md` with no English name, or an English name built from something other than the English term in `begrep.md`.
- An aggregate or entity in `begrep.md` with no lifecycle (creation, states, termination) in `hendelser.md`, or a lifecycle that covers only the normal flow and no exceptions.
- An aggregate or entity in `begrep.md` with no row in `## Opprinnelse` in `systemstotte.md`, or a row with no owner of the truth when it comes from more than one source.
- A scenario in `systemstotte.md` that uses an actor, term, rule or event the other boxes do not hold.
- Something parked as out of scope in one box but used as if in scope in another.
- A marker (`[NYTT BEGREP: …]` and the like) still standing in a box after its target box has a post for it; list open markers by target box as work waiting, not as breaks.

A missing box is one finding, not a break per line. Skip boxes that do not exist yet.

## Downstream terms

`downstream.alias_used` lists aliases standing in other agents' documents, often because a term was agreed or renamed after they wrote. Judge each in its sentence: a plain word such as «status» about something other than the term is no break. The rest are not breaks in the boxes, and Melling does not edit those documents: show them after the breaks as one list per document, with alias → term, so the user can hand it to the agent that owns it. When one alias keeps meaning something `begrep.md` has no term for, that is a missing term: propose it as a break under Begrep.

`downstream.modeled_as_entity` is a name another agent models with relations (an ER or class diagram) while `begrep.md` holds it as a Domenebegrep, or as a Verdiobjekt away from the entry it belongs to: the boxes then ask no lifecycle or origin for something the system stores and changes. It is a break under Begrep: ask the user whether the term is an entity, and if so move it to Entiteter, which makes `mm_trace` ask for its lifecycle and origin. `downstream.unknown_types` are names in those diagrams that no term matches; technical types (a session, an outbox) are fine, a domain concept is a missing term.

## Hand back

Group the breaks by box, most costly first. Offer to fix them box by box through «Arbeid med en boks» in `{skill-root}/SKILL.md`, or to put them in `innboks.md` with `kilde: Melling RT` for later.

End with the boxes that are not `final`, from `status.per_box`, each with its count of `[ASSUMPTION: …]`, because Sally, Winston and the agents that slice and build read only `final` as confirmed. Offer to settle the assumptions box by box, `mal.md` first since its criteria carry the most: confirm each with the user (the tag goes) or move it to `## Åpne spørsmål`, then close the box as «When the run closes» in `{skill-root}/SKILL.md` says, setting `status: final` only when `mm_trace` has nothing left for it.
