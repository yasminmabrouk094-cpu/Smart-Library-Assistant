# Live discussion script

The brief asks for four things in the demo: open the OWL file in Protégé, run the reasoner and show a query
result, say which facts and axioms produced it, then change one relevant fact, re-run and explain the new result.
Total planned time: 9 minutes of demo plus 1 minute of buffer. If the discussion slot is longer, add the Q&A
section at the end.

## Before you start (do this 10 minutes before the slot)
[ ] Protégé 5.6 open with ontology/library.owl already loaded (File > Open, answer
Yes to "Open as ontology").

[ ] Window > Tabs > DL Query enabled, so you do not have to hunt for it on screen.
[ ] Reasoner set to HermiT (Reasoner > HermiT), and you have pressed Ctrl+R once to
confirm it works.

[ ] Font size up (View > Increase font size or Ctrl+Shift++), and the Individuals
tab tree collapsed so the class list is readable.

[ ] tests/library-inconsistent.owl also open in a second Protégé window (or ready in a
file manager) in case you need the consistency demo.

[ ] Screenshots of every screen in this script on the desktop, in case the projector or
the laptop fails. The PDF of this package also has the ontology source.
Suggested speaking split, adjust to what each of you actually built: one person drives the laptop, one explains the
idea, one explains the axioms, one answers questions.

## 0:00 - 1:00 The problem (no clicking yet)
Say:
In Project 1 we built a Library Book Finder. A visitor chose a book, and A* found the shortest path from the
entrance to that book's shelf. That answers "how do I walk there". But a real visitor asks a harder question first:
which book should I look for, and can I actually reach it? For Project 2 we built a knowledge base of the same
library. It stores only the simple facts: which shelf a book is on, which room that shelf is in, how many copies
are free today, what level the book is written for, and which rooms have step-free access. Everything a visitor
wants to know is inferred by the reasoner, not stored.

## 1:00 - 2:00 Open the file and show what is inside
Click: Classes tab, expand Book, expand Textbook.
This is an OWL 2 DL ontology. On the left are the classes: Book, Textbook with five subject families under it,
Novel, Shelf, Room. Below that are the object properties and the data properties. Under Individuals you can
see eight books, four shelves and three rooms.
Point at BeginnerBook in the class tree:
These classes with a definition are the important ones. BeginnerBook is defined as "a Book whose reading level
is Beginner". We never put a book into it by hand.

## 2:00 - 3:00 Run the reasoner
Press Ctrl+R (Reasoner > HermiT > Start reasoner). Point at the bottom right corner, which reports that the
ontology is consistent.

CF321 Project 2 - Library Knowledge Base

page 19

HermiT just checked the whole ontology for contradictions. It reports that the ontology is consistent, and that
no class is unsatisfiable. That is the consistency check the brief asks for, and test 8 in our test document
shows what happens when we do break it.

## 3:00 - 4:30 Show a query result and explain where it came from
Click: DL Query tab, paste BeginnerBook, set the query type to Instances, press Execute.
Two books come back: Python Basics and Mathematics for Computing. Those two facts are nowhere in the
file.
Then show the axiom. In the DL Query tab, click BeginnerBook in the results, or go to the Classes tab and select it:
The axiom is this one: BeginnerBook is equivalent to Book and hasReadingLevel value Beginner. The facts
we typed are only "Python Basics hasReadingLevel Beginner". The reasoner applied the definition to the fact
and produced the class membership.

## 4:30 - 6:00 The inference that needs two steps
DL Query: AccessibleBook, Instances. Execute.
Seven books come back. Look at what is missing: Advanced Machine Learning. To get this list the reasoner
had to do two things. First, we never store which room a book is in. We store that a book is on a shelf, and that
the shelf is in a room, and the ontology has a property chain that says locatedInRoom follows from
locatedOnShelf then shelfInRoom. So the reasoner gives every book a room. Second, a room is an
AccessibleRoom only if it has step-free access. The main reading room and the quiet study room have it. The
basement store does not. Advanced Machine Learning is on Shelf D, Shelf D is in the basement store, so it is
not an accessible book. Python Basics is on Shelf A in the main reading room, so it is.
If you have time, show Book and locatedInRoom some Room and note that locatedInRoom is empty in the Individuals
tab before reasoning and full after it.

## 6:00 - 7:30 Change one fact, re-run, explain the new result
Click: Individuals tab, PythonBasics, in the Property assertions box find hasReadingLevel Beginner, delete it,
add hasReadingLevel Intermediate (Add button, or type in the "New" row). Press Ctrl+R again.
DL Query: BeginnerBook, Instances, Execute.
Before the change, Python Basics was a beginner book. I changed one value, its reading level, from Beginner
to Intermediate. Now the beginner list contains only Mathematics for Computing. Nothing else changed:
Python Basics is still accessible, still has three copies free, still on Shelf A. This is the point of the project. The
answer was never written down, so changing one input changes the answer immediately, and the reasoner
also tells us which other answers stay the same.
Optional second change if you have 30 seconds: change PythonBasics locatedOnShelf to ShelfD and re-run, and
Python Basics drops out of AccessibleBook too.
Undo the change before the next group (Ctrl+Z, or close without saving and reopen the file).

## 7:30 - 8:30 Consistency check (the negative test)
Open tests/library-inconsistent.owl (or add the triple AlAyyam a ProgrammingTextbook live) and press Ctrl+R.
Here I added one wrong fact: our novel Al-Ayyam is also declared a programming textbook. Textbook and
Novel are disjoint classes, so the reasoner refuses the whole ontology and tells us it is inconsistent. That is
why the consistency check matters: a knowledge base that silently accepts contradictions can prove anything.
Close without saving.

CF321 Project 2 - Library Knowledge Base

page 20

## 8:30 - 9:00 Close
To summarise: the ontology stores facts, the reasoner produces the knowledge. Subclass inference, six
defined classes, one property chain, a transitive prerequisite relation and a consistency check. The A* search
from Project 1 finds the path; this knowledge base decides which shelf is worth walking to. The full package,
README, queries and test cases are in our GitHub repository.

## Questions you are likely to get, with short answers
Why HermiT and not Pellet? Both handle this ontology. HermiT ships with Protégé and supports the OWL 2
property chain we use, so it is one click and no download. Pellet gives the same answers here.
What is the difference between asserted and inferred? Asserted means written in the file. Inferred means the
reasoner derived it from the axioms. In Protégé, inferred types have a + in the Types box.
Why not just store the room on the book? Because then the file could contradict itself: a book in the main
reading room on a shelf that moved to the basement. With the chain, the room is a consequence of the shelf, so
there is only one place to update.
Which property cannot be functional here?
locatedInRoom, because it comes from a property chain and OWL 2 DL does not allow cardinality on it.
Did you use SWRL? No. Everything the brief asks for is expressible in OWL 2 DL, and HermiT supports OWL 2
DL natively, so rules were not needed. SWRL would add complexity without adding a result.
What would break the ontology? Two reading levels for one book (functional property plus all-different levels),
a book with two titles (cardinality restriction), or a book typed as both Novel and Textbook (disjointness). All three
are in tests/test-cases.md.
Is this OWL DL or OWL Lite? OWL 2 DL. It uses property chains, cardinality restrictions, defined classes and
disjointness, which are outside OWL Lite.

## If something goes wrong on the day
• The reasoner hangs or errors: switch to Pellet (Reasoner > Pellet), or reopen the
file and start HermiT again. The ontology is small, so this is nearly always a stale Protégé session.

• The DL Query tab returns nothing: check the query type is Instances and that the
reasoner has been started in this session.

• Protégé will not open the file: open ontology/library.ttl instead and choose
"Turtle" as the format. The axioms are identical.

• The laptop dies: show the screenshots, then walk through tests/reasoner-run-log.txt
(saved by running tools/run_reasoner.py before the discussion).

CF321 Project 2 - Library Knowledge Base

page 21

