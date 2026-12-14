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

Your lens: <Logic | Language and links | Outside world | EARS>
Apply every class of your lens from <path to DEFECTS.md>, to every rule, edge case,
open question and story in scope. Exhaustive: every rule in scope checked against every class.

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

- **Logic**: Missing state, Collision, Two readings, Formula, Validation outcome. With a model (`MODEL.md`), this lens writes each scenario on a computed figure as inputs of the model, and reports each branch of the model that no rule states.
- **Language and links**: Term drift, Plain words, Ripple, Missed place, Overclaim, Rule in rationale, Ownership.
- **Outside world**: Inference leak, Design mismatch, Code claim, Convention override, Source claim.
- **EARS**: No response; for a spec that stores its rules as EARS requirements, also EARS form, with `EARS.md` and the full spec in place of the file below. As the spec under review, give this lens a file with the output of `spec_lint.py <spec> --rules-only`. Give it no sibling spec, design or code. That output also holds the out-of-scope list and the open questions that are open: the lens names the one that holds a point, and does not raise that point. Its closing list also holds the number of sentences in each EARS pattern.

The closing list of checked rule IDs is the completion check: a lens that skipped a rule in scope runs again on that rule.

After a grill or a batch of review replies, run every lens on the changed rules before the gate. Put the decisions in the prompt. This pass counts as a round under the cap in `SKILL.md` step 8.

A check pass (`SKILL.md` step 8) is one subagent, not three. Give it the changed rows and the rows that cite them, not the whole spec, and run it on a smaller model. `spec_lint.py <spec> --rules-only` prints the rows with no rationale.
