"""Runs HermiT and writes the inferred results into app/smart-library-assistant.html."""
import json, re
from pathlib import Path
from owlready2 import World, sync_reasoner_hermit
ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app" / "smart-library-assistant.html"
html = APP.read_text(encoding="utf-8")
CLASSES = ["BeginnerBook","AdvancedBook","AccessibleBook","OnLoanBook"]
def one(v): return (v[0] if v else None) if isinstance(v, list) else v
def export(tag, path):
    old = json.loads(re.search(r"<!--EXPORT:%s-->\n(.*?)\n<!--/EXPORT" % tag, html, re.S).group(1))
    world = World(); onto = world.get_ontology((ROOT / path).as_uri()).load()
    ids = [b["id"] for b in old["books"]]
    # asserted facts are read before reasoning
    direct = {i: [p.name for p in onto[i].requiresPrerequisite] for i in ids}
    with onto: sync_reasoner_hermit(world, infer_property_values=True)
    members = {c: sorted(i.name for i in onto[c].instances()) for c in old["defined_classes"]}
    for b in old["books"]:
        x = onto[b["id"]]; room = one(x.locatedInRoom); shelf = one(x.locatedOnShelf)
        feats = sorted(f.name for f in room.hasAccessibilityFeature)
        b.update(readingLevel=one(x.hasReadingLevel).name, shelf=shelf.name, room=room.name,
                 roomLabel=str(one(room.label)), roomAccessibilityFeatures=feats,
                 availableCopyCount=one(x.availableCopyCount), copyCount=one(x.hasCopyCount),
                 topics=[t.name for t in x.hasTopic],
                 memberships={c: b["id"] in members[c] for c in CLASSES})
        b["prerequisites"] = [{"id": p.name, "title": str(one(p.hasTitle)), "direct": p.name in direct[b["id"]]}
                              for p in x.requiresPrerequisite]
        b["derivation"] = {}
        if b["memberships"]["AccessibleBook"]:
            b["derivation"]["AccessibleBook"] = {"asserted_facts":
                [f"{b['id']} locatedOnShelf {shelf.name}", f"{shelf.name} shelfInRoom {room.name}"] +
                [f"{room.name} hasAccessibilityFeature {f}" for f in feats]}
    old["defined_classes"] = members
    for c, v in members.items(): old["axioms"]["defined_classes"][c]["instances"] = v
    old["counts"] = {"books": len(ids), **{c: len(members[c]) for c in CLASSES}}
    old["ontology"]["file"] = path
    return old
new = {"baseline": export("baseline", "ontology/library.owl"),
       "after": export("after", "tests/library-modified-reading-level.owl")}
for tag, data in new.items():
    m = re.search(r"<!--EXPORT:%s-->\n(.*?)\n<!--/EXPORT" % tag, html, re.S)
    html = html[:m.start(1)] + json.dumps(data, indent=1) + html[m.end(1):]
APP.write_text(html, encoding="utf-8")
print("App updated with fresh HermiT results.")
