# EARS specs

Use this file when a spec stores its rules as **EARS** requirements: its rule tables have a Pattern column, or the user asks for EARS. EARS is the Easy Approach to Requirements Syntax (Alistair Mavin, <https://alistairmavin.com/ears/>). Any other spec keeps the project's format, and EARS is then only the red-team lens of `DEFECTS.md`.

Every other step of `SKILL.md` applies as written. This file adds the form of a rule row.

## Templates

A requirement is one sentence in one of these forms, word for word. The keywords and "shall" are bold.

| Pattern | Form |
|---------|------|
| Ubiquitous | The \<system\> **shall** \<response\>. |
| Event | **When** \<trigger\>, the \<system\> **shall** \<response\>. |
| State | **While** \<state\>, the \<system\> **shall** \<response\>. |
| Unwanted | **If** \<unwanted case\>, **then** the \<system\> **shall** \<response\>. |
| Optional | **Where** \<feature is included\>, the \<system\> **shall** \<response\>. |
| Complex | **While** \<state\>, **when** \<trigger\>, the \<system\> **shall** \<response\>. Any two or more keyword clauses, in this order: While, When or If. |

## Row format

`| BR-17.2 | State | **While** a member holds fewer than 4 statements, the section **shall** offer an add. | <rationale> |`

- A rule keeps its number. A rule with more than one requirement adds a decimal: BR-17.1, BR-17.2. A cite of BR-17 covers each of them.
- A number is never changed or used again (`SKILL.md` step 7). A retired row keeps its number, holds `Retired` in the Pattern cell, and reads `Retired (<date>): <reason>` in the rule cell. Example: `| BR-17.3 | Retired | Retired (3 Dec 2026): replaced by BR-17.4. | |`.
- The rationale of a rule stands in its first row. The later rows of that rule have an empty rationale.
- The rules section opens with a legend: the table of patterns, the name of the system, and the two sentences on numbers and rationales.
- A sentence in a requirement holds 30 words or fewer.

## Constraints

Each row with an EARS pattern meets all of these. The lint tests 1 to 6 (`ears-pattern`). The EARS form class of `DEFECTS.md` tests 7 to 11 in a recast (below). In a red-team pass, the form is not material (`RED-TEAM.md`).

1. **One sentence, one "shall".** Two responses are two rows.
2. **The system is the subject.** "the \<system\>" stands directly before "shall". The system is the product, or one named part of it: a page, a section, a field. Name one system in a row.
3. **The row starts with "The" or with a keyword.** A lead-in such as "In this release," or "In the move," goes into the response.
4. **The label agrees with the keywords.** Ubiquitous has none.
5. **A condition stands in a keyword clause.** Write no "unless", "until", "only when" or "only if". A case that changes the response is a row of its own.
6. **A trigger comes from outside the system.** A user acts, a request arrives, a date comes, another system calls. An action of the system itself is part of the response: write "The platform shall change no date in the move", not "When the move runs, …".
7. **Ubiquitous holds always.** A row that holds only after an event or in a state takes When or While.
8. **While names a state that a tester can set**: a state of the system or of its data. A state of the document ("while no rule says so") is no state.
9. **If/then names a case that the product does not want**: a refusal, a failure, a race. A normal, wanted event takes When.
10. **The response is one thing that a tester can observe.**
11. **Each While and each If has its opposite.** Another row, or an open question, holds the other state or case.

## Rows that are not EARS

Some rule text has no EARS form. Give such a row one of these labels, and write no "shall" in it.

- **Definition**: the row says what a term, a list or a value means, or how the user picks a value.
- **Permission**: the row says what can occur, or what another spec or a later rule decides.

A sentence that states a behaviour of the system is never a Definition. "A save with both is refused" is a requirement.

## Recast of an existing spec

1. Map each sentence of each source rule to one or more rows. Add nothing and lose nothing: the same nouns, qualifiers, bounds and cites.
2. Copy by script, word for word: each rationale, and every section that holds no rule (scope, data, edge cases, open questions). Compare the copies by script.
3. A section that the recast adds (Flow, States, API) adds no rule. Each line cites the row that it follows from.
4. Run the lint until it reports nothing.
5. Run fresh subagents. Give each one a part of the rules, the source and the recast. Each compares every source sentence with its rows, and applies the EARS form class.
6. Run one more fresh subagent on the claim: it reads every EARS row against the templates and the constraints above.
7. Apply the findings, and run a check pass on the rows that changed (`SKILL.md` step 8).

Done when: the lint reports nothing, and one pass of steps 5 and 6 returns no finding on meaning and none on form.

## The claim

Say that a spec is "in EARS" only with the figures of `spec_lint.py <spec> --ears-count` beside it, in the chat, the commit and the pull request text. For example: "94 of 123 rows are EARS requirements; 24 are Definition rows and 5 are Permission rows. The lint passes." Name each constraint that a row still breaks.
