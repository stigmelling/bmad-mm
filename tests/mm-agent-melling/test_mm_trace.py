# /// script
# requires-python = ">=3.11"
# dependencies = ["pytest"]
# ///
"""Tests for mm_trace.py: run with `uv run --with pytest pytest tests/mm-agent-melling`."""
import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/mm-agent-melling/scripts/mm_trace.py"

BEGREP = """# Begrep
## Ord med flere betydninger
- **løp:** delt i BG-1 og BG-2.

## Aggregater
| ID | Norsk | Engelsk | Alias og varianter | Definisjon | Merknad |
|---|---|---|---|---|---|
| BG-1 | Arrangement | Event | løp (delvis), konkurranse | x | Peker på BG-9. |
| BG-2 | Løp | Race | dag, mellomtid | x | |
| BG-3 | Strekktid | Race | mellomtid | x | |
| BG-4 | Brikke |  | ecard | x | |

## Utenfor scope
- Gafling: venter.
"""
AKTORER = """# Aktører
- **AK-1 — Deltager:** bruker [NYTT BEGREP: brikke] og [NYTT BEGREP: gafling] og [NYTT BEGREP: klasse (alias: kategori)] og [NY AKTØR: Speaker].
<!-- **AK-99 — i kommentar:** -->
"""


INNBOKS = """# Innboks

## 2026-12-06 · begrep · Sally: ux-epic ordre
funn
status: utsatt

## 2026-12-06 · regler · Winston: arch-spine
funn

## 2026-12-06 · begrep · Melling AK
funn
status: avklart 2026-12-06 — definert

## 2026-12-06 · mal · Melling RT
funn
status: innarbeidet 2026-12-06 → mal.md

## feil overskrift
funn
status: avvist 2026-12-06: dobbelt
"""


def run(tmp_path):
    (tmp_path / "begrep.md").write_text("---\nstatus: final\n---\n" + BEGREP + "\n[ASSUMPTION: x]\n<!-- [ASSUMPTION: i kommentar] -->\n", encoding="utf-8")
    (tmp_path / "innboks.md").write_text(INNBOKS, encoding="utf-8")
    (tmp_path / "aktorer.md").write_text(AKTORER, encoding="utf-8")
    out = subprocess.run([sys.executable, str(SCRIPT), "--folder", str(tmp_path)], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def test_begrep_checks(tmp_path):
    b = run(tmp_path)["begrep"]
    assert b["missing_english"] == ["BG-4"]
    assert b["duplicate_english"] == [{"engelsk": "race", "ids": ["BG-2", "BG-3"]}]
    assert b["shared_alias"] == [{"alias": "mellomtid", "ids": ["BG-2", "BG-3"], "decided": False}]
    assert b["alias_is_term"] == [{"alias": "løp", "on": "BG-1", "term_of": "BG-2", "decided": True}]


def test_markers_and_ids(tmp_path):
    r = run(tmp_path)
    stale = [m["marker"] for m in r["markers"]["stale"]]
    assert stale == ["[NYTT BEGREP: brikke]", "[NYTT BEGREP: gafling]"]
    assert [m["marker"] for m in r["markers"]["open"]["begrep"]] == ["[NYTT BEGREP: klasse (alias: kategori)]"]
    assert [m["marker"] for m in r["markers"]["open"]["aktorer"]] == ["[NY AKTØR: Speaker]"]
    assert r["ids"]["dangling"] == [{"in": "begrep.md", "id": "BG-9"}]


def test_missing_folder(tmp_path):
    out = subprocess.run([sys.executable, str(SCRIPT), "--folder", str(tmp_path / "nope")], capture_output=True, text=True)
    assert out.returncode == 1


def test_status_and_inbox(tmp_path):
    r = run(tmp_path)
    assert r["status"]["final_with_assumptions"] == [{"box": "begrep.md", "assumptions": 1}]
    assert r["status"]["per_box"] == {"begrep.md": {"status": "final", "assumptions": 1}, "aktorer.md": {"status": None, "assumptions": 0}}
    ib = r["inbox"]
    assert ib["open"] == 2 and ib["open_by_box"] == {"begrep": 1, "regler": 1}
    assert ib["bad_status"] == [{"entry": "2026-12-06 · begrep · Melling AK", "status": "avklart"}]
    assert ib["bad_heading"] == ["feil overskrift"]


def test_origin(tmp_path):
    (tmp_path / "systemstotte.md").write_text("# S\n## Opprinnelse\n| BG-1 | Arrangement | hentes fra AK-4 |\n\n## Scenarier\nBG-2\n", encoding="utf-8")
    r = run(tmp_path)
    assert r["origin"] == {"section": True, "missing": ["BG-2", "BG-3", "BG-4"]}


def test_lifecycle(tmp_path):
    (tmp_path / "hendelser.md").write_text("# H\n## Livssykluser\n### BG-1 — Arrangement\nx\n### BG-3 — Strekktid\n## Integritetsregler\n### BG-2\n", encoding="utf-8")
    assert run(tmp_path)["lifecycle"] == {"missing": ["BG-2", "BG-4"]}


def test_downstream(tmp_path):
    box = tmp_path / "boxes"
    box.mkdir()
    (box / "begrep.md").write_text(BEGREP, encoding="utf-8")
    ux = tmp_path / "ux"
    (ux / "epic").mkdir(parents=True)
    (ux / ".working").mkdir()
    (ux / "epic" / "EXPERIENCE.md").write_text("Konkurranse og mellomtid. Ikke «konkurranse». Arrangement-konkurranse. <!-- konkurranse -->\n", encoding="utf-8")
    (ux / ".working" / "skisse.md").write_text("konkurranse\n", encoding="utf-8")
    out = subprocess.run([sys.executable, str(SCRIPT), "--folder", str(box), "--also", str(ux), "--also", str(tmp_path / "nope")],
                         capture_output=True, text=True, check=True)
    d = json.loads(out.stdout)["downstream"]
    assert d["missing_folders"] == [str(tmp_path / "nope")]
    assert d["alias_used"] == [
        {"alias": "konkurranse", "term": "Arrangement", "id": "BG-1", "files": {"ux/epic/EXPERIENCE.md": 1}},
        {"alias": "mellomtid", "term": "Løp", "id": "BG-2", "files": {"ux/epic/EXPERIENCE.md": 1}},
    ]


def test_box_terms_and_sources(tmp_path):
    (tmp_path / "begrep.md").write_text(BEGREP.replace("| BG-1 | Arrangement | Event | løp (delvis), konkurranse | x |",
                                                       "| BG-1 | Arrangement | Event | løp (delvis), konkurranse | en konkurranse |"), encoding="utf-8")
    (tmp_path / "regler.md").write_text(
        "Regler med `kilde: hypotese` er ønsket praksis.\n"
        "- **RP-1 — A:** En konkurranse og «konkurranse». tjener: MH-1. kilde: bransjepraksis\n"
        "- **RP-2 — B:** x. tjener: MH-1. kilde: bruker 2026-12-07\n"
        "- **RP-3 — C:** x. tjener: MH-1. kilde: lov/forordning (AK-1)\n", encoding="utf-8")
    out = subprocess.run([sys.executable, str(SCRIPT), "--folder", str(tmp_path)], capture_output=True, text=True, check=True)
    r = json.loads(out.stdout)
    assert r["boxes"] == ["begrep.md", "regler.md"]
    assert r["regler"]["bad_source"] == [{"id": "RP-2", "kilde": "bruker 2026-12-07"}]
    assert r["terms"]["alias_used"] == [
        {"alias": "konkurranse", "term": "Arrangement", "id": "BG-1", "files": {"begrep.md": 1, "regler.md": 1}}]
    assert "downstream" not in r


def test_event_names(tmp_path):
    (tmp_path / "hendelser.md").write_text(
        "# H\n## Hendelser\n| ID | Hendelse | Engelsk | Utløser |\n|---|---|---|---|\n"
        "| HE-1 | Deltager startet | `CompetitorStarted` | x |\n| HE-2 | Deltager startet på nytt | CompetitorStarted | x |\n"
        "| HE-3 | Startliste låst |  | x |\n## Livssykluser\n| HE-9 | ikke her |  |\n", encoding="utf-8")
    h = run(tmp_path)["hendelser"]
    assert h == {"english_column": True, "missing_english": ["HE-3"],
                 "duplicate_english": [{"engelsk": "CompetitorStarted", "ids": ["HE-1", "HE-2"]}]}
    (tmp_path / "hendelser.md").write_text("# H\n## Hendelser\n| ID | Hendelse |\n|---|---|\n| HE-1 | x |\n", encoding="utf-8")
    assert run(tmp_path)["hendelser"] == {"english_column": False, "missing_english": [], "duplicate_english": []}


def test_downstream_diagrams(tmp_path):
    box = tmp_path / "boxes"
    box.mkdir()
    (box / "begrep.md").write_text(
        "# Begrep\n## Aggregater\n| ID | Norsk | Engelsk | Alias og varianter | Definisjon | Merknad |\n|---|---|---|---|---|---|\n"
        "| BG-1 | Resultat | Result | | x | Rot. |\n| BG-2 | Klubb | Club | | x | Rot. |\n"
        "## Verdiobjekter\n| ID | Norsk | Engelsk | Alias og varianter | Definisjon | Merknad |\n|---|---|---|---|---|---|\n"
        "| BG-3 | Stempling | Punch | | x | Hører til BG-1. |\n| BG-4 | Brikketid | CardTime | | x | Hører til BG-3. |\n"
        "## Domenebegrep\n| ID | Norsk | Engelsk | Alias og varianter | Definisjon | Merknad |\n|---|---|---|---|---|---|\n"
        "| BG-5 | Faktura | Invoice | | x | |\n", encoding="utf-8")
    arch = tmp_path / "arch"
    arch.mkdir()
    (arch / "spine.md").write_text(
        "```mermaid\nerDiagram\n  Result ||--o{ Punch : har\n  Club ||--o{ Invoice : faktureres\n  Club ||--o{ CardTime : rart\n  Session {\n    string id\n  }\n```\n"
        "```mermaid\nclassDiagram\n  class Outbox\n  Result \"1\" --> \"*\" Punch\n```\n", encoding="utf-8")
    out = subprocess.run([sys.executable, str(SCRIPT), "--folder", str(box), "--also", str(arch)], capture_output=True, text=True, check=True)
    d = json.loads(out.stdout)["downstream"]
    assert [(m["name"], m["kind"]) for m in d["modeled_as_entity"]] == [("CardTime", "verdiobjekt"), ("Invoice", "domenebegrep")]
    assert [u["name"] for u in d["unknown_types"]] == ["Outbox", "Session"]
