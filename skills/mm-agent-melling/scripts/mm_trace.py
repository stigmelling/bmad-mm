#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""mm_trace: deterministic red-thread checks across the Mellings metode box documents.

Reads the box documents in an analysis folder and prints JSON with:
  begrep.missing_english      BG entries with no English term
  begrep.duplicate_english    English terms used by more than one BG entry
  begrep.shared_alias         aliases on more than one BG entry (decided: listed under «Ord med flere betydninger»)
  begrep.alias_is_term        an alias of one entry that is the Norwegian or English term of another
  markers.stale               markers whose target box already holds the word (remove them)
  markers.open                markers still waiting, by target box
  ids.dangling                ids referenced in a box but defined nowhere (only for boxes that exist)
  status.per_box              each box's frontmatter status and its number of [ASSUMPTION: …] outside comments
  status.final_with_assumptions  boxes marked `status: final` that still hold [ASSUMPTION: …]
  origin.missing              aggregates and entities in begrep.md with no row in systemstotte.md «Opprinnelse»
  lifecycle.missing           aggregates and entities in begrep.md with no `### BG-x` under hendelser.md «Livssykluser»
  inbox.open / open_by_box    open inbox entries (no status line, or status: utsatt)
  inbox.bad_status / bad_heading  entries whose status or heading is outside the format in SKILL.md
  terms.alias_used            aliases used in place of the term in the boxes themselves (same filter as below;
                              in begrep.md only the Definisjon and Merknad columns are read)
  hendelser.english_column    whether the «Hendelser» table has an Engelsk column (template 1.1.0)
  hendelser.missing_english / duplicate_english  HE rows with no English name, English names used twice
  regler.bad_source           rule posts whose `kilde:` is none of the five sources the template allows
  downstream.alias_used       with --also: aliases used in place of the term in other agents' documents
                              (aliases of 5+ letters not decided under «Ord med flere betydninger»;
                              text in «» or `` is a deliberate mention and is skipped)
  downstream.modeled_as_entity  with --also: names in an erDiagram or classDiagram there that take part in a relation
                              but are a Domenebegrep in begrep.md, or a Verdiobjekt not related to the entry its
                              Merknad says it «Hører til» (no lifecycle or origin is asked for either)
  downstream.unknown_types    with --also: names in those diagrams that are no English or Norwegian term in begrep.md
Exit 0 always when the folder exists; the caller judges the findings.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

BOXES = {
    "aktorer.md": "AK",
    "mal.md": "MH",
    "begrep.md": "BG",
    "regler.md": "RP",
    "hendelser.md": "HE",
    "systemstotte.md": "SC",
}
MARKER_TARGET = {"NY AKTØR": "aktorer", "NYTT MÅL": "mal", "NYTT BEGREP": "begrep", "NY REGEL": "regler"}
ID_RE = re.compile(r"\b(AK|MH|BG|RP|HE|SC)-(\d+)\b")
DEF_RES = [
    re.compile(r"\*\*((?:AK|MH|BG|RP|HE|SC)-\d+)\b"),
    re.compile(r"^\|\s*((?:AK|MH|BG|RP|HE|SC)-\d+)\s*\|", re.M),
    re.compile(r"^#+\s*((?:AK|MH|BG|RP|HE|SC)-\d+)\b", re.M),
]
INBOX_BOXES = {"aktorer", "mal", "begrep", "regler", "hendelser", "systemstotte", "ukjent"}
STATUS_RE = re.compile(r"^status:\s*(\S+)", re.M)
MARKER_RE = re.compile(r"\[(NY AKTØR|NYTT MÅL|NYTT BEGREP|NY REGEL):\s*([^\]]+)\]")


def norm(word: str) -> str:
    word = re.sub(r"\([^)]*\)", "", word)  # drop "(Eventor)", "(delvis)"
    return re.sub(r"\s+", " ", word).strip().strip("«»\"'*").lower()


def strip_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def section(text: str, heading: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def parse_begrep(text: str):
    entries = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and re.fullmatch(r"BG-\d+", cells[0]):
            aliases = [a for a in (norm(x) for x in cells[3].split(",")) if a]
            entries.append({"id": cells[0], "norsk": cells[1], "engelsk": cells[2], "alias": aliases})
    return entries


def decided_words(text: str) -> set:
    return {norm(w) for w in re.findall(r"^\s*-\s*\*\*([^*:]+)", section(text, "Ord med flere betydninger"), re.M)}


def check_begrep(text: str):
    entries = parse_begrep(text)
    decided = decided_words(text)
    out = {"entries": len(entries), "missing_english": [], "duplicate_english": [], "shared_alias": [], "alias_is_term": []}
    by_en, by_alias, terms = defaultdict(list), defaultdict(list), {}
    for e in entries:
        en = e["engelsk"].strip()
        if not en or en in {"-", "?", "—"}:
            out["missing_english"].append(e["id"])
        else:
            by_en[en.lower()].append(e["id"])
        terms[norm(e["norsk"])] = e["id"]
        if en:
            terms[en.lower()] = e["id"]
        for a in set(e["alias"]):
            by_alias[a].append(e["id"])
    out["duplicate_english"] = [{"engelsk": k, "ids": v} for k, v in by_en.items() if len(v) > 1]
    out["shared_alias"] = [{"alias": k, "ids": v, "decided": k in decided} for k, v in by_alias.items() if len(v) > 1]
    for a, ids in by_alias.items():
        owner = terms.get(a)
        for i in ids:
            if owner and owner != i:
                out["alias_is_term"].append({"alias": a, "on": i, "term_of": owner, "decided": a in decided})
    return entries, out


def check_inbox(text: str):
    out = {"open": 0, "open_by_box": defaultdict(int), "bad_status": [], "bad_heading": []}
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        heading = block.splitlines()[0].strip()
        parts = [p.strip() for p in heading.split("·")]
        if len(parts) < 3 or parts[1] not in INBOX_BOXES:
            out["bad_heading"].append(heading)
        statuses = STATUS_RE.findall(block)
        last = statuses[-1].rstrip(":") if statuses else None
        if last and last not in {"innarbeidet", "avvist", "utsatt"}:
            out["bad_status"].append({"entry": heading, "status": last})
        elif last in (None, "utsatt"):
            out["open"] += 1
            out["open_by_box"][parts[1] if len(parts) > 1 else "?"] += 1
    out["open_by_box"] = dict(out["open_by_box"])
    return out


SOURCES = ("konkurransefortrinn", "bransjepraksis", "lånt fra annen bransje", "lov/forordning", "hypotese")


def alias_scan(entries, decided: set):
    """Return a function that counts aliases standing in place of their term in a text."""
    terms = {norm(e["norsk"]) for e in entries} | {e["engelsk"].strip().lower() for e in entries}
    aliases = [(a, e) for e in entries for a in sorted(set(e["alias"])) if len(a) >= 5 and a not in terms and a not in decided]

    def scan(text: str, rel: str, used: dict):
        text = re.sub(r"«[^»]*»|`[^`]*`", " ", strip_comments(text).lower())
        for a, e in aliases:
            n = len(re.findall(rf"(?<![\wæøå-]){re.escape(a)}(?![\wæøå-])", text))
            if n:
                used.setdefault(a, {"alias": a, "term": e["norsk"], "id": e["id"], "files": {}})["files"][rel] = n
    return scan


def ranked(used: dict):
    return sorted(used.values(), key=lambda u: -sum(u["files"].values()))


def begrep_prose(text: str) -> str:
    """The Definisjon and Merknad cells of the BG rows: the only prose in begrep.md that must use terms."""
    rows = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.fullmatch(r"BG-\d+", cells[0]):
            rows.append(" | ".join(cells[4:6]))
    return "\n".join(rows)


def check_sources(text: str):
    bad = []
    for line in text.splitlines():
        m = re.match(r"^\s*-\s*\*\*(RP-\d+)", line)
        if not m:
            continue
        for value in re.findall(r"kilde:\s*([^.\n]*)", line):
            if not value.strip().lower().startswith(SOURCES):
                bad.append({"id": m.group(1), "kilde": value.strip()})
    return bad


def check_events(text: str):
    rows, header = [], None
    for line in section(text, "Hendelser").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) > 1 and cells[0] == "ID":
            header = [c.lower() for c in cells]
        elif len(cells) > 1 and re.fullmatch(r"HE-\d+", cells[0]):
            rows.append(cells)
    out = {"english_column": bool(header and "engelsk" in header), "missing_english": [], "duplicate_english": []}
    if not out["english_column"]:
        return out
    col, by_en = header.index("engelsk"), defaultdict(list)
    for cells in rows:
        en = cells[col].strip("` ") if col < len(cells) else ""
        if not en or en in {"-", "?", "—"}:
            out["missing_english"].append(cells[0])
        else:
            by_en[en].append(cells[0])
    out["duplicate_english"] = [{"engelsk": k, "ids": v} for k, v in by_en.items() if len(v) > 1]
    return out


KINDS = {"Aggregater": "aggregat", "Entiteter": "entitet", "Verdiobjekter": "verdiobjekt", "Domenebegrep": "domenebegrep"}
MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)```", re.S)
ER_REL = re.compile(r"^\s*([A-Za-z_][\w-]*)\s+[|}{o.\-]{4,}\s+([A-Za-z_][\w-]*)\s*:", re.M)
ER_BOX = re.compile(r"^\s*([A-Za-z_][\w-]*)\s*\{", re.M)
CL_REL = re.compile(r'^\s*([A-Za-z_]\w*)\s*(?:"[^"]*"\s*)?(?:<\|--|--\|>|\*--|--\*|o--|--o|-->|<--|\.\.>|<\.\.|\.\.\|>|--|\.\.)\s*(?:"[^"]*"\s*)?([A-Za-z_]\w*)', re.M)
CL_DEF = re.compile(r"^\s*class\s+([A-Za-z_]\w*)", re.M)


def term_kinds(begrep_text: str) -> dict:
    """Map each English and Norwegian term, lowercased, to its BG id and classification."""
    kinds = {}
    for heading, kind in KINDS.items():
        for line in section(begrep_text, heading).splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 6 or not re.fullmatch(r"BG-\d+", cells[0]):
                continue
            e = {"id": cells[0], "norsk": cells[1], "engelsk": cells[2]}
            owner = re.search(r"Hører til (BG-\d+)", cells[5])
            info = {"id": e["id"], "term": e["norsk"], "kind": kind, "owner": owner.group(1) if owner else None}
            kinds[e["engelsk"].strip().lower()] = info
            kinds[norm(e["norsk"]).replace(" ", "")] = info
    return kinds


def diagram_names(text: str):
    """Names in Mermaid erDiagram and classDiagram blocks: ({name: names it is related to}, names only defined)."""
    partners, defined = defaultdict(set), set()
    for block in MERMAID_RE.findall(text):
        kind = block.strip().split(None, 1)[0] if block.strip() else ""
        rel, box = {"erDiagram": (ER_REL, ER_BOX), "classDiagram": (CL_REL, CL_DEF)}.get(kind, (None, None))
        if rel is None:
            continue
        for a, b in rel.findall(block):
            partners[a].add(b)
            partners[b].add(a)
        defined.update(box.findall(block))
    return partners, defined - set(partners)


def check_downstream(scan, folders, kinds=None):
    out = {"folders": [], "missing_folders": [], "alias_used": [], "modeled_as_entity": [], "unknown_types": []}
    used, modeled, unknown = {}, {}, {}
    for folder in folders:
        if not folder.is_dir():
            out["missing_folders"].append(str(folder))
            continue
        out["folders"].append(str(folder))
        for path in sorted(folder.rglob("*.md")):
            if any(part.startswith(".") for part in path.relative_to(folder).parts):
                continue
            text, rel = path.read_text(encoding="utf-8"), f"{folder.name}/{path.relative_to(folder)}"
            scan(text, rel, used)
            if kinds is None:
                continue
            partners, defined = diagram_names(strip_comments(text))
            for name in sorted(set(partners) | defined):
                info = kinds.get(name.lower())
                if info is None:
                    unknown.setdefault(name, {"name": name, "files": []})["files"].append(rel)
                    continue
                if name not in partners:
                    continue
                owned = info["kind"] == "verdiobjekt" and any(
                    (kinds.get(p.lower()) or {}).get("id") == info["owner"] for p in partners[name])
                if info["kind"] in ("verdiobjekt", "domenebegrep") and not owned:
                    modeled.setdefault(name, {"name": name, **info, "files": []})["files"].append(rel)
    out["alias_used"] = ranked(used)
    out["modeled_as_entity"] = list(modeled.values())
    out["unknown_types"] = list(unknown.values())
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--folder", required=True, help="the analysis folder holding the box documents")
    ap.add_argument("--also", action="append", default=[], help="a folder of other agents' documents to check for aliases (repeatable)")
    args = ap.parse_args()
    folder = Path(args.folder)
    if not folder.is_dir():
        print(json.dumps({"error": f"folder not found: {folder}"}))
        return 1

    raw = {name: (folder / name).read_text(encoding="utf-8") for name in BOXES if (folder / name).exists()}
    finals, per_box = [], {}
    for name, text in raw.items():
        m = re.match(r"^---\n(.*?)\n---", text, re.S)
        n = len(re.findall(r"\[ASSUMPTION", strip_comments(text)))
        st = re.search(r"^status:\s*(\S+)", m.group(1), re.M) if m else None
        per_box[name] = {"status": st.group(1).strip("\"'") if st else None, "assumptions": n}
        if per_box[name]["status"] == "final" and n:
            finals.append({"box": name, "assumptions": n})
    texts = {name: strip_comments((folder / name).read_text(encoding="utf-8")) for name in BOXES if (folder / name).exists()}
    result = {"folder": str(folder), "boxes": sorted(texts)}

    words_in = defaultdict(set)  # target box -> normalized words it holds
    if "begrep.md" in texts:
        entries, result["begrep"] = check_begrep(texts["begrep.md"])
        for e in entries:
            words_in["begrep"].update([norm(e["norsk"]), e["engelsk"].lower(), *e["alias"]])
        words_in["begrep"].update(norm(w) for w in re.findall(r"^\s*-\s*([^:]+):", section(texts["begrep.md"], "Utenfor scope"), re.M))
    if "aktorer.md" in texts:
        words_in["aktorer"].update(norm(n) for n in re.findall(r"\*\*AK-\d+\s*[—-]\s*([^:*]+)", texts["aktorer.md"]))

    stale, open_ = [], defaultdict(list)
    for name, text in texts.items():
        for kind, body in MARKER_RE.findall(text):
            target = MARKER_TARGET[kind]
            word = norm(body.split("(alias:")[0].split(":")[0] if kind != "NYTT MÅL" else body)
            item = {"in": name, "marker": f"[{kind}: {body.strip()}]"}
            if target in words_in and word in words_in[target]:
                stale.append(item)
            else:
                open_[target].append(item)
    result["markers"] = {"stale": stale, "open": dict(open_)}

    defined = set()
    for text in texts.values():
        for rx in DEF_RES:
            defined.update(rx.findall(text))
    present = {BOXES[n] for n in texts}
    dangling = []
    for name, text in texts.items():
        for pre, num in sorted(set(ID_RE.findall(text)), key=lambda t: (t[0], int(t[1]))):
            ref = f"{pre}-{num}"
            if pre in present and ref not in defined:
                dangling.append({"in": name, "id": ref})
    result["ids"] = {"defined": len(defined), "dangling": dangling}

    result["status"] = {"final_with_assumptions": finals, "per_box": per_box}
    structural_ids = []
    if "begrep.md" in texts:
        structural = section(texts["begrep.md"], "Aggregater") + section(texts["begrep.md"], "Entiteter")
        structural_ids = re.findall(r"^\|\s*(BG-\d+)\s*\|", structural, re.M)
    if "begrep.md" in texts and "hendelser.md" in texts:
        lifecycles = set(re.findall(r"^###\s*(BG-\d+)\b", section(texts["hendelser.md"], "Livssykluser"), re.M))
        result["lifecycle"] = {"missing": [i for i in structural_ids if i not in lifecycles]}
    if "begrep.md" in texts and "systemstotte.md" in texts:
        ids = structural_ids
        origin = section(texts["systemstotte.md"], "Opprinnelse")
        result["origin"] = {"section": bool(origin.strip()), "missing": [i for i in ids if not re.search(rf"\b{i}\b", origin)]}
    if "begrep.md" in texts:
        scan, used = alias_scan(entries, decided_words(texts["begrep.md"])), {}
        for name, text in texts.items():
            scan(begrep_prose(text) if name == "begrep.md" else text, name, used)
        result["terms"] = {"alias_used": ranked(used)}
        if args.also:
            result["downstream"] = check_downstream(scan, [Path(f) for f in args.also], term_kinds(texts["begrep.md"]))
    if "hendelser.md" in texts:
        result["hendelser"] = check_events(texts["hendelser.md"])
    if "regler.md" in texts:
        result["regler"] = {"bad_source": check_sources(texts["regler.md"])}
    inbox = folder / "innboks.md"
    if inbox.exists():
        result["inbox"] = check_inbox(strip_comments(inbox.read_text(encoding="utf-8")))

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
