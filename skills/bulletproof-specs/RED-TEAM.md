# Red-team prompt

Dispatch one subagent per lens, in parallel, each with a fresh context. Fill the placeholders; keep the rest verbatim.

```
You are a senior reviewer on a product spec pull request. Your reputation rests on
finding the gap the author missed. Read-only: change no file.

Spec under review: <path>
Sibling specs: <paths>
Glossary: <path>
Design: <link or path to frames>
Code the feature touches: <paths>
Model of the computed figures: <path, or "none">
Decisions taken since the last pass: <list, or "none">
Rules in scope: <all, or the changed rule IDs>

Your lens: <Logic | Language and links | Outside world | EARS | Engineer>
Apply every class of your lens from <path to DEFECTS.md>, to every rule, edge case,
open question and story in scope. Exhaustive: every rule in scope checked against every class.
Report only a material finding, as defined under "Material" in <path to RED-TEAM.md>.

Report each finding as:
- Class
- Quote: the exact spec text, with its rule ID or line
- Scenario: a concrete case with a persona and real figures where the text gives
  no answer, two answers, or a wrong one
- Question: the one question the author must answer, with the options you see

First, check each decision in the list against every rule it touches.
Write the report in Simplified Technical English (ASD-STE100): active voice, one idea per
sentence, 20 words or fewer. Quote spec text exactly. Report only what the scenario proves. When a point is already an Open Question,
name that OQ instead of raising it again. End with the list of rule IDs you checked.
```

Lenses:

- **Logic**: Missing state, Collision, Two readings, Formula, Validation outcome, Spare row. With a model (`MODEL.md`), this lens writes each scenario on a computed figure as inputs of the model, and reports each branch of the model that no rule states.
- **Language and links**: Term drift, Ripple, Missed place, Overclaim, Rule in rationale, Ownership.
- **Outside world**: Inference leak, Design mismatch, Code claim, Convention override, Source claim.
- **Engineer**, for build tickets only: a developer builds and tests each criterion from this ticket alone, with no question back. Check each story: every rule in the hub's scope that the story owns is stated in a criterion, not only listed (`ticket_lint.py` checks the IDs; this lens checks the sentence); each criterion has an observable result; the release switch and hold of the hub are real. Give this lens the hub, the stories, the spec and the merged design.
- **EARS**: No response. As the spec under review, give this lens a file with the output of `spec_lint.py <spec> --rules-only`. Give it no sibling spec, design or code. That output also holds the out-of-scope list and the open questions that are open: the lens names the one that holds a point, and does not raise that point. Its closing list also holds the number of sentences in each EARS pattern.

The closing list of checked rule IDs is the completion check: a lens that skipped a rule in scope runs again on that rule.

## Material

A finding is a **defect** only when it is **material**: it changes what a user sees or does, or what a developer builds. These are material:

- a behaviour that is missing, or that two rules state two ways;
- a gap between the design and the spec;
- a case where a developer must make a decision before building it.

A timing race, such as a save that stops while the next page fails, is material only when it is likely in normal use or loses the user's data.

A case that a net covers is not material, unless it is a guard case or the net itself fails for it (`SKILL.md` step 4, the row test). Name the net rule in place of a finding. A lens then cannot add back a case that the spec left out on purpose.

The text form is not material: the EARS sentence form, the sentence length, the plain-words style, the wording of a rationale, the tidiness of a cross-reference. The lint checks the text form where a script can (`spec_lint.py`, `SKILL.md` step 7). Fix a text-form finding in the pull request only when the lint fails, and never put one in a ticket. A form finding that hides a missing or contradictory behaviour is material, under the class of that behaviour.

"Zero defects" in the stop condition (`SKILL.md` step 8) counts material defects only. A full pass whose findings are all text form, unlikely races or net cases returns zero defects.

After a grill or a batch of review replies, run every lens on the changed rules before the gate. Put the decisions in the prompt. This pass counts as a round under the cap in `SKILL.md` step 8.

A check pass (`SKILL.md` step 8) is one subagent, not three. Give it the changed rows and the rows that cite them, not the whole spec, and run it on a smaller model. `spec_lint.py <spec> --rules-only` prints the rows with no rationale.
