# CF321 Project 2: Library Knowledge Base

**Course:** Fundamentals of Artificial Intelligence (CF321), Faculty of Computers and Information Technology, Innovation University
**Project title:** Library Knowledge Base: an OWL ontology that reasons about books, shelves and readers
**Team:**

| # | Student name | Student ID |
|---|--------------|------------|
| 1 | Yasmin Mabrouk Gahein | 24030180 |
| 2 | Hager Nasser Salah | 24030307 |
| 3 | Zenaib Tarek Elkamar | 24030297 |
| 4 | Shahed Mahamed | 24030036 |

---

## 1. The idea

Project 1 built a **Library Book Finder**: an A* search that finds the shortest walking
path from the library entrance to the shelf of a book the visitor chose. A* answers
"how do I walk there". It cannot answer "which book should I look for, and can I
actually reach it".

Project 2 adds that missing half. We wrote an **OWL 2 DL ontology** of the same
library: the books, the shelves they stand on, the rooms those shelves are in, the
reading level of each book, its topics, its prerequisites, and which rooms are
accessible. The ontology stores only the simple facts a librarian would write down.
Everything a visitor actually wants to know is **inferred by the reasoner**.

The intended user is a student standing at the library desk with a question like
"I am new to programming, I need a book I can borrow today, and I cannot use stairs".
No single record in the library answers that. The reasoner combines the reading
level, the availability count, the shelf, the room and the room's accessibility
feature and returns the books that fit.

The demo story is: Project 1 finds the path to a shelf, Project 2 knows which shelf
is worth walking to.

## 2. The questions the knowledge base answers

| # | Question | How it is answered |
|---|----------|--------------------|
| Q1 | Which books are suitable for a beginner? | `BeginnerBook` is a defined class (Book with reading level Beginner) |
| Q2 | Which books can I reach without stairs? | `AccessibleBook` = Book located in some `AccessibleRoom`, where the room is reached through a property chain |
| Q3 | Which books are completely out on loan? | `OnLoanBook` = Book with `availableCopyCount` 0 |
| Q4 | Which books must I read before this one? | `requiresPrerequisite` is transitive, so indirect prerequisites appear by themselves |
| Q5 | Which textbooks cover artificial intelligence? | DL query combining the class `Textbook` with `hasTopic value ArtificialIntelligence` |

None of these class memberships is typed into the file. All five are produced by
running the reasoner, and section 7 shows how to reproduce each one.

## 3. Files in this package

```
cf321-project2/
  README.md                                  this file
  Project2-Ontology-and-README.pdf           the whole package as one PDF
  ontology/
    library.owl                              the OWL ontology, RDF/XML (open this in Protege)
    library.ttl                              the same ontology in Turtle (easier to read/diff)
  queries/
    dl-queries.md                            the DL Query tab queries and their answers
    sparql-queries.rq                        SPARQL queries and what each one answers
  tests/
    test-cases.md                            test table: input, expected, actual, verdict
    reasoner-run-log.txt                     real output of the reasoner over all test cases
    library-modified-reading-level.owl       test 6: one fact changed (reading level)
    library-modified-shelf.owl               test 7: one fact changed (shelf)
    library-inconsistent.owl                 test 8: a deliberate contradiction
  tools/
    run_reasoner.py                          runs every test and writes the run log
    export_inferred_facts.py                 runs HermiT and loads the results into the app
  app/
    smart-library-assistant.html             integrated application (creativity bonus)
  demo/
    demo-script.md                           10 minute live discussion script
```

The two ontology files contain exactly the same axioms. `library.ttl` is the file we
edited by hand because Turtle is readable; `library.owl` is the RDF/XML serialisation
of it, which is what Protégé opens and what the submission expects.

## 4. How to open the ontology in Protégé

1. Install Protégé 5.6 (desktop) from protege.stanford.edu. Java 11 or newer is needed.
2. `File > Open...`, choose `ontology/library.owl`, and answer **Yes** to "Open as ontology".
3. The Active ontology tab shows the ontology IRI `http://www.semanticweb.org/cf321/library`.
   The file imports nothing, so there is nothing to download.
4. Entities are in the tabs Classes, Object properties, Data properties, Individuals.
   Every entity has an `rdfs:label` and most have an `rdfs:comment`, so the Protégé
   views read like a glossary.
5. Use `Window > Tabs > DL Query` to get the query tab used in section 7
   (Protégé 5.6 ships it, it is just not visible by default).

## 5. Which reasoner to run, and why

Use **HermiT** (`Reasoner > HermiT > Start reasoner`, or Ctrl+R). Protégé 5.6 bundles it,
so nothing has to be installed.

HermiT was chosen because the ontology is OWL 2 DL and uses one OWL 2 feature that a
plain RDFS or OWL 1 reasoner would ignore: a **property chain axiom**
(`locatedInRoom` is defined as `locatedOnShelf o shelfInRoom`). HermiT supports it, and
it also gives us the two checks the brief asks for: it reports the ontology as
inconsistent when we assert a contradiction, and it lists any unsatisfiable class.

**Pellet** is an acceptable alternative and handles the same axioms; if you switch,
expect the same results. Do not use the "RDF(S) reasoner" or "OWL 1" settings for the
demo, because the property chain would be dropped and `AccessibleBook` would come out
empty.

After `Start reasoner`, inferences are visible in two places:

- `Individuals` tab, pick an individual: its **Types** box shows the asserted type in
  normal text and the inferred types with a `+` (yellow) marker.
- `Classes` tab, pick a class: the **Instances** panel lists inferred individuals too.
- `DL Query` tab with **Instances** selected returns inferred instances.

## 6. Ontology design

### 6.1 Classes

| Class | Parent | Meaning |
|-------|--------|---------|
| `LibraryResource` | (top) | everything the library owns |
| `Book` | LibraryResource | a physical book |
| `Textbook` | Book | a book written for study |
| `ProgrammingTextbook`, `AITextbook`, `DataScienceTextbook`, `DatabaseTextbook`, `MathematicsTextbook` | Textbook | subject families, matching the Project 1 catalogue |
| `Novel` | Book | fiction, disjoint with Textbook |
| `Shelf` | LibraryResource | a shelf |
| `Room` | LibraryResource | a room |
| `ReadingLevel` | (top) | individuals: Beginner, Intermediate, Advanced |
| `Topic` | (top) | individuals: Programming, ArtificialIntelligence, DataScience, Databases, Mathematics, Literature |
| `AccessibilityFeature` | (top) | individuals: StepFreeAccess, InductionLoop |
| `AccessibleRoom` | defined | Room with `hasAccessibilityFeature value StepFreeAccess` |
| `AccessibleShelf` | defined | Shelf with `shelfInRoom some AccessibleRoom` |
| `AccessibleBook` | defined | Book with `locatedInRoom some AccessibleRoom` |
| `BeginnerBook` | defined | Book with `hasReadingLevel value Beginner` |
| `AdvancedBook` | defined | Book with `hasReadingLevel value Advanced` |
| `OnLoanBook` | defined | Book with `availableCopyCount value 0` |

"Defined" means the class has an `owl:equivalentClass` axiom. Nothing is ever typed
into a defined class by hand: the reasoner decides membership.

### 6.2 Object properties

| Property | Domain | Range | Characteristics |
|----------|--------|-------|-----------------|
| `hasTopic` | Book | Topic | |
| `hasReadingLevel` | Book | ReadingLevel | functional (one level per book) |
| `locatedOnShelf` | Book | Shelf | |
| `shelfInRoom` | Shelf | Room | |
| `locatedInRoom` | Book | Room | produced by the chain `locatedOnShelf o shelfInRoom` |
| `hasAccessibilityFeature` | | AccessibilityFeature | used on rooms |
| `requiresPrerequisite` | Book | Book | transitive |

Design note: `locatedInRoom` is produced by a property chain, so OWL 2 DL treats it as non-simple and does not allow functional or cardinality axioms on it. `shelfInRoom` and `locatedOnShelf` are left without a functional axiom to keep the model small; the one-level-per-book rule is on `hasReadingLevel`.

### 6.3 Data properties

| Property | Domain | Range |
|----------|--------|-------|
| `hasTitle` | Book | xsd:string |
| `hasCallNumber` | Book | xsd:string |
| `hasPublicationYear` | Book | xsd:integer |
| `hasCopyCount` | Book | xsd:integer |
| `availableCopyCount` | Book | xsd:integer |
| `shelfCode` | Shelf | xsd:string |

### 6.4 The axioms that do the reasoning

| # | Axiom | What it is for |
|---|-------|----------------|
| A1 | `ProgrammingTextbook subClassOf Textbook subClassOf Book`, and the same for the other four families | a book inherits its superclasses without being typed with them |
| A2 | `Book`, `Shelf`, `Room` pairwise disjoint; `Textbook` disjoint with `Novel` | makes contradictions detectable (test 8) |
| A3 | `Beginner`, `Intermediate`, `Advanced` all different | one book cannot be two levels at once |
| A4 | `hasReadingLevel` functional | with A3, a book with two levels becomes inconsistent |
| A5 | `requiresPrerequisite` transitive | indirect prerequisites are inferred (inference 9) |
| A6 | `locatedInRoom` = `locatedOnShelf o shelfInRoom` (property chain) | a book's room follows from its shelf (inference 6) |
| A7 | the six `owl:equivalentClass` definitions in 6.1 | classification of individuals (inferences 2, 3, 4, 5, 7, 8) |
| A8 | `Book subClassOf hasTitle exactly 1 xsd:string`, `Book subClassOf hasReadingLevel exactly 1 ReadingLevel` | consistency checking: a book with two titles or two reading levels is a contradiction (a missing one is not flagged, because of the Open World Assumption) |
| A9 | the domain and range axioms in 6.2 | types inferred from the way individuals are used (inference 10) |

### 6.5 Individuals

Rooms: `MainReadingRoom` and `QuietStudyRoom` (both step-free, the study room also has
an induction loop), `BasementStore` (no accessibility feature, and deliberately left
without an explicit type).

Shelves: `ShelfA`, `ShelfB` (main reading room), `ShelfC` (quiet study room), `ShelfD`
(basement store, also left without an explicit type).

Books: the four books of the Project 1 catalogue (`PythonBasics`,
`ArtificialIntelligenceBook`, `DataScienceBook`, `DatabaseSystems`) plus four more so that the
inferences have something to contrast: `MachineLearningFoundations` (needs Python
Basics), `AdvancedMachineLearning` (needs Machine Learning Foundations, and sits in the
basement store), `MathematicsForComputing` (second beginner book), and `AlAyyam`, a
novel, which shows that the book classes and the fiction class stay separate.

## 7. How to reproduce each result

Open `ontology/library.owl`, start HermiT, then use the `DL Query` tab (set the query
type to **Instances** for every query below). The full list with exact syntax is in
`queries/dl-queries.md`.

| # | Inference | Facts entered by hand | Axiom that produces it | Where to see it |
|---|-----------|----------------------|------------------------|-----------------|
| 1 | `PythonBasics` is a `Textbook` and a `Book` | `PythonBasics a ProgrammingTextbook` | A1 | DL Query `Textbook`, or the Types box of `PythonBasics` |
| 2 | `PythonBasics`, `MathematicsForComputing` are `BeginnerBook` | their `hasReadingLevel` is `Beginner` | A7 | DL Query `BeginnerBook` |
| 3 | `ArtificialIntelligenceBook`, `AdvancedMachineLearning` are `AdvancedBook` | their `hasReadingLevel` is `Advanced` | A7 | DL Query `AdvancedBook` |
| 4 | `ArtificialIntelligenceBook` is an `OnLoanBook` | `availableCopyCount 0` | A7 | DL Query `OnLoanBook` |
| 5 | `MainReadingRoom`, `QuietStudyRoom` are `AccessibleRoom` | each has `hasAccessibilityFeature StepFreeAccess` | A7 | DL Query `AccessibleRoom` |
| 6 | every book has a `locatedInRoom` value | only `locatedOnShelf` and `shelfInRoom` are asserted | A6 | DL Query `Book and locatedInRoom some Room`, or the Property assertions box of a book (inferred values shown) |
| 7 | 7 of the 8 books are `AccessibleBook`; `AdvancedMachineLearning` is not | the shelf facts plus the room features | A6 + A7 | DL Query `AccessibleBook` |
| 8 | `ShelfA`, `ShelfB`, `ShelfC` are `AccessibleShelf`, `ShelfD` is not | `shelfInRoom` plus the room features | A7 | DL Query `AccessibleShelf` |
| 9 | `AdvancedMachineLearning` requires `PythonBasics` | only the two direct prerequisites are asserted | A5 | DL Query `Book and requiresPrerequisite value PythonBasics` |
| 10 | `BasementStore` is a `Room` and `ShelfD` is a `Shelf` | neither is typed; they only appear in a `shelfInRoom` assertion | A9 | Individuals tab, `BasementStore` under `Room` after reasoning |

Inference 7 is the one worth showing in the demo, because it needs two steps: the chain
gives each book a room, and the defined class then decides accessibility. It also gives
a negative case: `AdvancedMachineLearning` is on `ShelfD`, `ShelfD` is in the basement
store, and the basement store has no step-free access, so it is correctly left out.

## 8. Reproduce everything with one command

`tools/run_reasoner.py` loads the ontology with the same HermiT reasoner through the
`owlready2` Python library, runs every test case, and prints PASS or FAIL against the
expected results.

```
pip install owlready2        # needs Java 11 or newer on the PATH
python3 tools/run_reasoner.py
```

The script saves its output to `tests/reasoner-run-log.txt` and ends with `RESULT: all checks passed` when every result matches.

## Integrated application

Open `app/smart-library-assistant.html` in any browser. Answer three questions (reading level, stairs, today). The books shown are filtered using the classes HermiT inferred, the library map highlights their shelves, and **Why?** shows the facts and axioms.

To reproduce the connection between the reasoner and the app:

```
pip install owlready2
python3 tools/export_inferred_facts.py
```

It runs HermiT on the baseline and on the modified ontology and writes both results into the app. Reload the page, then use the "Load second export" button to show the effect of the changed fact.

## 9. What is not modelled, and why

- **Loans, dates and borrowers.** The ontology has a snapshot `availableCopyCount`
  instead of loan records. Modelling loans would need time-indexed individuals, which
  is beyond the project and would make the demo harder to explain.
- **One individual per title, not per copy.** The copy count is a number, so
  "copy 3 is damaged" cannot be said. This keeps the individual list short enough to
  show on screen.
- **Path finding.** OWL reasons about classes and individuals, not about shortest
  paths. Project 1's A* stays the path finder; the ontology supplies the knowledge
  that decides which shelf is worth walking to.
- **The map geometry.** Grid cells and obstacles from Project 1 are not in the
  ontology, because nothing in the queries needs them.

## 10. Notes for the discussion

- The reasoner, not the file, produces every claim in section 7. Removing the
  `owl:equivalentClass` of `BeginnerBook` and re-running makes all beginner results
  disappear, which shows where the knowledge lives.
- Changing one fact changes the answer, which is test 6 and test 7 in
  `tests/test-cases.md`, and is the change we make live in the demo.
- Adding one contradiction (test 8) makes HermiT refuse the whole ontology. That is the
  consistency check the brief asks for.
