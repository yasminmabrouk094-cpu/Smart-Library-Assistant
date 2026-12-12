# DL Query tab queries

Open `ontology/library.owl` in Protégé, start the HermiT reasoner
(`Reasoner > HermiT > Start reasoner`), open `Window > Tabs > DL Query`,
paste one expression below and press **Execute**.

Set the query type to **Instances** for Q1 to Q10. Every result below was produced by
HermiT and can be re-checked with `python3 tools/run_reasoner.py`.

| # | Query (paste into the DL Query box) | Instances returned | What it answers |
|---|-------------------------------------|--------------------|-----------------|
| Q1 | `BeginnerBook` | `MathematicsForComputing`, `PythonBasics` | Which books suit a beginner? |
| Q2 | `AdvancedBook` | `AdvancedMachineLearning`, `ArtificialIntelligenceBook` | Which books assume experience? |
| Q3 | `OnLoanBook` | `ArtificialIntelligenceBook` | Which books are all out on loan? |
| Q4 | `AccessibleRoom` | `MainReadingRoom`, `QuietStudyRoom` | Which rooms are step-free? |
| Q5 | `AccessibleShelf` | `ShelfA`, `ShelfB`, `ShelfC` | Which shelves can be reached without stairs? |
| Q6 | `AccessibleBook` | `AlAyyam`, `ArtificialIntelligenceBook`, `DataScienceBook`, `DatabaseSystems`, `MachineLearningFoundations`, `MathematicsForComputing`, `PythonBasics` | Which books are reachable without stairs? (`AdvancedMachineLearning` is correctly missing: it is in the basement store) |
| Q7 | `Book and locatedInRoom some Room` | all eight books | Shows the property chain `locatedOnShelf o shelfInRoom` working: no `locatedInRoom` fact is stored |
| Q8 | `Book and requiresPrerequisite value PythonBasics` | `AdvancedMachineLearning`, `MachineLearningFoundations` | Which books need Python Basics? `AdvancedMachineLearning` only needs Machine Learning Foundations, so its row is produced by transitivity |
| Q9 | `Textbook and hasTopic value ArtificialIntelligence` | `AdvancedMachineLearning`, `ArtificialIntelligenceBook`, `MachineLearningFoundations` | Which textbooks cover AI? |
| Q10 | `hasReadingLevel exactly 1 ReadingLevel` | all eight books | Cardinality query: every book has exactly one reading level |

Two extra queries that show the class hierarchy working (set the query type to
**Subclasses**):

| # | Query | Subclasses returned |
|---|-------|---------------------|
| Q11 | `Textbook` | `AITextbook`, `DataScienceTextbook`, `DatabaseTextbook`, `MathematicsTextbook`, `ProgrammingTextbook` |
| Q12 | `Book` | the five textbook families plus `Novel` |

## Why these queries are the interesting ones

Q1, Q2 and Q3 are single-class lookups: they only work because the class is *defined* by
an `owl:equivalentClass` axiom. Without the definition the reasoner would return nothing.

Q6 is the two-step query. The reasoner first derives `locatedInRoom` for each book from
the property chain, then checks whether that room is an `AccessibleRoom`. If you turn the
reasoner off, Q6 returns an empty list, which is a quick way to show the audience that
the answer is inferred and not stored.

Q8 is the transitivity query. `AdvancedMachineLearning` has exactly one asserted
prerequisite, so its second prerequisite can only come from the transitive axiom.

## Protégé tips

- The DL Query tab has a checkbox for "Query for" (Instances, Subclasses, Equivalent
  classes, Superclasses, Annotations). If a query returns nothing, check that it is on
  **Instances**.
- Names must be typed exactly as the entity names in the ontology: `BeginnerBook`, not
  `beginner book`. Protégé's autocompletion appears as you type.
- If the reasoner has never been started in this session, every defined class looks
  empty. Press `Ctrl+R` first.
