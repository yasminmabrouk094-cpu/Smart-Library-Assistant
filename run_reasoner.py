"""Runs HermiT on every test ontology, prints PASS/FAIL and saves tests/reasoner-run-log.txt."""
from pathlib import Path
from owlready2 import World, sync_reasoner_hermit, OwlReadyInconsistentOntologyError
ROOT = Path(__file__).resolve().parent.parent
log = []; failed = []
def say(s): print(s); log.append(s)
BOOKS = {"AlAyyam","ArtificialIntelligenceBook","DataScienceBook","DatabaseSystems",
         "MachineLearningFoundations","MathematicsForComputing","PythonBasics"}
BASE = {"BeginnerBook": {"MathematicsForComputing","PythonBasics"},
        "AdvancedBook": {"AdvancedMachineLearning","ArtificialIntelligenceBook"},
        "OnLoanBook": {"ArtificialIntelligenceBook"}, "AccessibleBook": BOOKS,
        "AccessibleRoom": {"MainReadingRoom","QuietStudyRoom"},
        "AccessibleShelf": {"ShelfA","ShelfB","ShelfC"}}
def run(path, expected):
    say(f"\n== {path}")
    world = World(); onto = world.get_ontology((ROOT / path).as_uri()).load()
    try:
        with onto: sync_reasoner_hermit(world, infer_property_values=True)
    except OwlReadyInconsistentOntologyError:
        ok = expected is None
        say(("PASS" if ok else "FAIL") + " ontology is inconsistent")
        if not ok: failed.append(path)
        return
    if expected is None:
        say("FAIL expected an inconsistency"); failed.append(path); return
    bad = [c.name for c in world.inconsistent_classes()]
    say(f"consistent, unsatisfiable classes: {bad or 'none'}")
    for name, want in expected.items():
        got = {i.name for i in onto[name].instances()}
        say(f"{'PASS' if got == want else 'FAIL'} {name}: {sorted(got)}")
        if got != want: failed.append(f"{path} {name}")
run("ontology/library.owl", BASE)
run("tests/library-modified-reading-level.owl", {**BASE, "BeginnerBook": {"MathematicsForComputing"}})
run("tests/library-modified-shelf.owl", {**BASE, "AccessibleBook": BOOKS - {"PythonBasics"}})
run("tests/library-inconsistent.owl", None)
say("\nRESULT: " + ("all checks passed" if not failed else f"FAILED {failed}"))
(ROOT / "tests" / "reasoner-run-log.txt").write_text("\n".join(log), encoding="utf-8")
