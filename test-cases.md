# Test cases: input, expected result, actual result

Every test below was executed with the HermiT reasoner. Run `python3 tools/run_reasoner.py` to reproduce them; it saves the console output to `tests/reasoner-run-log.txt`.

Two ways to repeat a test by hand in Protégé:

- **Reasoner tests:** open the file, `Reasoner > HermiT > Start reasoner`, then run the
  DL Query shown in the table.
- **Consistency tests:** open the file and start the reasoner; Protégé reports
  "Ontology is inconsistent" in the explanation dialog and marks the contradictory
  individual.

---

## Test 1: the baseline ontology is consistent

| | |
|---|---|
| File | `ontology/library.owl` |
| Action | Start HermiT, check consistency and look for unsatisfiable classes |
| Expected | Ontology is consistent; no unsatisfiable classes |
| Actual | Consistent; unsatisfiable classes: none |
| Verdict | PASS |

This is the check the brief asks for in step 3 ("Check ontology consistency"). It is not
trivial here: the ontology contains disjointness axioms, cardinality restrictions and a
property chain, any of which could have made a class unsatisfiable if the model were
wrong.

## Test 2: subclass membership is inferred

| | |
|---|---|
| Input | `PythonBasics` is asserted only as a `ProgrammingTextbook` |
| Query | DL Query: `Textbook`, Instances |
| Expected | `PythonBasics` appears, together with the other six textbooks, and `AlAyyam` (a novel) does not |
| Actual | `AdvancedMachineLearning`, `ArtificialIntelligenceBook`, `DataScienceBook`, `DatabaseSystems`, `MachineLearningFoundations`, `MathematicsForComputing`, `PythonBasics` |
| Verdict | PASS |

## Test 3: a defined class classifies an individual

| | |
|---|---|
| Input | `PythonBasics hasReadingLevel Beginner`, `MathematicsForComputing hasReadingLevel Beginner`, every other book Intermediate or Advanced |
| Query | DL Query: `BeginnerBook`, Instances |
| Expected | exactly `MathematicsForComputing` and `PythonBasics` |
| Actual | `MathematicsForComputing`, `PythonBasics` |
| Verdict | PASS |

`BeginnerBook` is never assigned by hand; membership comes from the
`owl:equivalentClass` axiom. The same test for `AdvancedBook` returns
`AdvancedMachineLearning` and `ArtificialIntelligenceBook`.

## Test 4: a data value drives a class membership

| | |
|---|---|
| Input | `ArtificialIntelligenceBook availableCopyCount 0`; every other book has at least 1 |
| Query | DL Query: `OnLoanBook`, Instances |
| Expected | only `ArtificialIntelligenceBook` |
| Actual | `ArtificialIntelligenceBook` |
| Verdict | PASS |

## Test 5: a property chain and a defined class together

| | |
|---|---|
| Input | Books are asserted with `locatedOnShelf` only; shelves are asserted with `shelfInRoom` only; `locatedInRoom` is never asserted. `MainReadingRoom` and `QuietStudyRoom` have `StepFreeAccess`; the basement store has no accessibility feature |
| Query | DL Query: `AccessibleBook`, Instances |
| Expected | `AlAyyam`, `ArtificialIntelligenceBook`, `DataScienceBook`, `DatabaseSystems`, `MachineLearningFoundations`, `MathematicsForComputing`, `PythonBasics` (7 books), and `AdvancedMachineLearning` missing because it sits on `ShelfD` in the basement store |
| Actual | exactly the seven books above; `AdvancedMachineLearning` absent |
| Verdict | PASS |

This is the strongest single test: it needs the property chain, the `AccessibleRoom`
definition, the `AccessibleBook` definition and the negative case to all be right.
`AccessibleShelf` gives the same result one level down: `ShelfA`, `ShelfB`, `ShelfC`.

## Test 6: changing one input fact changes what is inferred

| | |
|---|---|
| File | `tests/library-modified-reading-level.owl` |
| Change | `PythonBasics hasReadingLevel` changed from `Beginner` to `Intermediate` (one triple in the file) |
| Expected | `BeginnerBook` now contains only `MathematicsForComputing`; `PythonBasics` leaves `BeginnerBook`; nothing else changes |
| Actual | `BeginnerBook` = `MathematicsForComputing`; `AccessibleBook`, `OnLoanBook`, `AdvancedBook` unchanged |
| Verdict | PASS |

This is the "change one relevant fact, re-run the reasoner, explain the updated result"
step of the brief, and it is the change we make live in the demo. It shows the answer was
computed from the fact and not stored next to it.

## Test 7: a second single-fact change, on a different property

| | |
|---|---|
| File | `tests/library-modified-shelf.owl` |
| Change | `PythonBasics locatedOnShelf` changed from `ShelfA` to `ShelfD` (the basement store shelf) |
| Expected | `PythonBasics` drops out of `AccessibleBook`; its inferred `locatedInRoom` becomes `BasementStore`; everything else unchanged |
| Actual | `AccessibleBook` = 6 books without `PythonBasics`; `PythonBasics locatedInRoom BasementStore` |
| Verdict | PASS |

Worth having as a second case because it changes the *room*, which is two inference steps
away from the edited fact.

## Test 8: a contradiction is caught (negative test)

| | |
|---|---|
| File | `tests/library-inconsistent.owl` |
| Change | one added triple: `AlAyyam a ProgrammingTextbook` |
| Expected | the reasoner reports the ontology as inconsistent, because `Novel` and `Textbook` are disjoint and `AlAyyam` is asserted as a `Novel` |
| Actual | HermiT reports the ontology as inconsistent |
| Verdict | PASS |

A reasoner that stayed silent here would be a reasoner that is not doing the consistency
check at all, so this test protects the claim made in test 1.

## Test 9: cardinality restrictions are enforced

| | |
|---|---|
| Input | `Book subClassOf hasTitle exactly 1 xsd:string` and `Book subClassOf hasReadingLevel exactly 1 ReadingLevel` |
| Expected | no book is flagged; the eight books each have exactly one title and one reading level |
| Actual | consistent, no unsatisfiable individuals (part of the test 1 run) |
| Verdict | PASS |

If a book were added with two reading levels, `hasReadingLevel` being functional plus the
three reading levels being `owl:AllDifferent` would make the ontology inconsistent. That
is the intended behaviour and is why the restriction is there.

---

## Summary

| Test | What it proves | Result |
|------|----------------|--------|
| 1 | consistency checking works | PASS |
| 2 | subclass inference | PASS |
| 3 | defined class classification | PASS |
| 4 | data value drives classification | PASS |
| 5 | property chain + two definitions + negative case | PASS |
| 6 | changing a fact changes the inference (reading level) | PASS |
| 7 | changing a fact changes the inference (shelf) | PASS |
| 8 | a contradiction is detected | PASS |
| 9 | cardinality restrictions hold | PASS |
