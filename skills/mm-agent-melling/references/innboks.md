# Innboks

The outcome is that every open finding in `{analysis_folder}/innboks.md` is either written into the right box, rejected, or left open by the user's choice, and the inbox shows which. Sally and Winston read the boxes later without this conversation, so a finding lands only in the box it belongs to, in that box's terms, and only after the user has said yes.

## What you cannot infer

- The entry format is in `{skill-root}/SKILL.md` Conventions. Close an entry with `status: innarbeidet <dato> → <boks>.md`, `status: avvist <dato>: <grunn>` or `status: utsatt`, and no other word, because the open count and `mm_trace.py` read only these three.
- Weigh each finding against the box it names, and move it when it belongs elsewhere: a term used in a new meaning is Begrep, a "must always" is Regler, a state change is Hendelser. One finding can touch several boxes; propose each.
- A finding that contradicts something the box already says is a question for the user, shown side by side, not a quiet overwrite.
- An entry with `kilde: Melling SS` is also a gap under `## Hull` in `systemstotte.md`; when you close the entry, remove that gap from `## Hull` in the same step, because Sally and Winston read `## Hull` as what is still open, and the closed entry here keeps the history.
- Write the approved changes to a box through `bmad-facilitate` with intent `update`, the box's template and output path, and the approved findings as inputs, as under «Arbeid med en boks» in `{skill-root}/SKILL.md`. Group all approved findings for one box into one update run.

## Hand back

Show what was written to which box, what was rejected or deferred, and what still stands open. Suggest `RT` when three or more boxes changed.
