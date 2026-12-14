# Model

Use this file when a figure reads more than one input, or more than one record: a level, a score, a range, a total, a rank, or a yes-or-no that depends on them, such as "this field is a missing fact".

Prose rules for such a figure are patched case by case, and each patch opens the next case. On one spec, 28 of 107 review comments were new input combinations of one computation. A **model** finds those combinations before a reviewer does.

A model is a short script that computes the figure. It is a working file, not spec text. Keep it in a folder that outlasts the session, beside the ledger, and name its path at the gate. It stays out of the spec pull request, unless the user asks for it there.

## 1. Write the functions

One function for each figure: the recorded inputs go in, the result comes out (a value, a range, or "none"). Add one function for each thing the spec derives from the figure:

- which record or records the result comes from (the tie rule);
- what the user is offered to fill, and what the screen states as its source;
- the value as shown, after rounding.

Use plain code with no dependency. Take each table and cut point from the ledger.

Done when: each figure of the grid, and each thing derived from it, is one function.

## 2. Enumerate the domain

For each input, take its states from the grid: empty, each listed value, and each cut point with the value just below it. Then build every combination:

- of the inputs of one record;
- of two and of three records, for a figure that reads several records. Include two records with the same result.

Done when: the script runs every function on every combination, and each run returns one result.

## 3. Assert the invariants

An **invariant** is a sentence that must hold for every combination. Take each one from the project context, a rationale or a user decision, and assert it over the whole domain. The usual ones:

- **Total**: every combination gives exactly one result. No combination falls between two rules.
- **A fill stays inside the range**: when an empty input gets a value, the new result lies inside the range shown before.
- **An offer has an effect**: the screen offers an input to fill only when some value of it changes the result, and always when one does.
- **Each shown end has a source**: each end of a shown range comes from a record that the screen shows.
- **A tie has one answer**: two records with the same result give the same sources, whatever their order.
- **Shown and counted agree**: at each cut point, the rounded value on screen and the result fall on the same side.
- Each "never", "always" and "only" of a rationale.

A failed invariant is a decision, not a bug to patch. Put it to the user in the grill, with the smallest combination that fails as the example.

Done when: every invariant holds over the whole domain, or the user has decided its exception, and the exception is itself asserted.

## 4. Add the fixtures

A **fixture** is one named case with its expected result. Each worked example and each edge case of the figure is a fixture. Run them with the invariants.

Done when: every worked example and every edge case of the figure passes as a fixture.

## 5. Write the rules from the model

Each branch of a function becomes one rule row. Each exception that the user decided becomes a row, not a sentence in a rationale. The row states behaviour in the words of the product and cites nothing of the model.

Done when: each branch has a row, and each row of the figure has a branch.

## After the first draft

The model stays the first place of every change to the figure.

- **An edit**: change the model, run it, then change the row.
- **A red-team or review scenario**: add it as a fixture and run it. One clear answer that the text also gives needs no edit. One clear answer that the text gives two ways needs a wording fix. A failed invariant is a decision for the user.
- **A new invariant** from a reviewer joins step 3, and runs on every later edit.
