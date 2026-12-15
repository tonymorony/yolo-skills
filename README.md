# yolo-skills

Personal agent skills for Claude Code.

| Skill | What it does |
|---|---|
| [`bulletproof-specs`](skills/bulletproof-specs/SKILL.md) | Writes or hardens a product spec until an adversarial reviewer finds nothing: ground, grid, draft, red-team, grill, apply, repeat, gate. Nothing is pushed before the gate. |
| [`spec-review`](skills/spec-review/SKILL.md) | Reviews a design pull request against the spec it builds: splits the spec into atoms, traces them to the page, runs six lenses (Letter, Reason, Figures, Ripple, Claims, UX) as clean passes or parallel subagents by the size of the diff, reviews a stack on shared ground, reproduces each finding, and posts one GitHub review only after the gate. |

## Install

As a plugin, in Claude Code (2.1.275 or later):

```
/plugin install yolo-skills --marketplace tonymorony/yolo-skills
```

The plugin names the skills `yolo-skills:bulletproof-specs` and `yolo-skills:spec-review`.

As symlinks, from a local clone (edits take effect at once, with no plugin update):

```sh
git clone git@github.com:tonymorony/yolo-skills.git ~/devel/yolo-skills
ln -s ~/devel/yolo-skills/skills/bulletproof-specs ~/.claude/skills/bulletproof-specs
ln -s ~/devel/yolo-skills/skills/spec-review ~/.claude/skills/spec-review
```

## Sources

- The structure follows Matt Pocock's [`writing-for-agents`](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) (steps with completion criteria, disclosed reference, leading words).
- The lenses in `spec-review` come from a review of six design pull requests against one spec. `atoms.py` reads specs with BR, EC and OQ tables, and prose specs.
- `bulletproof-specs/spec_lint.py` checks a spec for duplicate and dangling IDs, code citations, missing paths, rules outside a table and, in a stack, IDs that a higher slice already uses. It also reports a citation in the agent context or the plans that names no row of its spec, or a Retired row (`--all-cites` checks every spec), and a rule ID in the glossary, where an entry names only its spec. `--rules-only` prints the rules with no rationale.
- `bulletproof-specs/MODEL.md` gives a computed figure a model: a short script with the functions, every combination of the inputs, the invariants and the fixtures. The rules are written from it, and a review scenario runs on it first.
- `bulletproof-specs/review_batches.py` counts the new threads of each review batch on a pull request. `spec_lint.py --growth` prints how much a spec grew in review, and `long-question` reports an open-question row of more than 80 words. The **round log** records each red-team pass, and the gate reads it.
- `spec_lint.py --base <trunk>` checks the IDs against the trunk: a row that left with no Retired row, a Retired row or a "Changed" note for an ID that the trunk never held, and new rule rows in a sibling spec. The lint also reports a glossary alias in a changed line. `bulletproof-specs/trunk_drift.py` lists the trunk commits since a branch was cut that touch the files of the change.
- `bulletproof-specs/ticket_lint.py` checks a hub ticket and its stories against the spec: a rule in the hub's Spec section that no story criterion cites, a criterion that cites a whole rule with sub-rules, a criterion outside the scope, a Business Rules entry that no criterion uses, a stale cite, a pointer to another ticket's criterion, a rich mention, and a hub whose Release section names no switch. On one slice, a reviewer found 9 such gaps by hand in four stories.
- `bulletproof-specs/EARS.md` holds the strict form of a spec that stores its rules as EARS requirements (Easy Approach to Requirements Syntax). The lint check `ears-pattern` tests that form, and `--ears-count` prints the share of rows that are EARS. The EARS lens of the red team runs on every spec.
- The defect classes in `DEFECTS.md` come from the reviewer comments on two real spec pull requests, about 160 comments in total.
- A red-team finding is a defect only when it is **material**: it changes what a user sees or does, or what a developer builds. The text form (EARS sentence form, sentence length, rationale wording) is the lint's work and goes to no ticket. A rare timing race counts only when it is likely in normal use or loses data. On one spec, a ticket of leftover findings held 47 items, and 5 of them were material.
- A **pattern** is a behaviour that more than one screen shows, such as a failed save or a leave dialog. Its **places** are every screen and state that shows it. `bulletproof-specs` gives a pattern one rule with an Applies to list, and a places table in each ticket that changes it. The Ripple lens of `spec-review` lists the places that a design pull request leaves out. The aim is to change a pattern everywhere at once, not one screen at a time.
