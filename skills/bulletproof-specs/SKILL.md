---
name: bulletproof-specs
description: Write or harden a product spec until an adversarial reviewer finds nothing. Use when drafting or revising a spec document, before a spec is pushed or its pull request is opened, or when review comments arrive on a spec. Use also when a design pull request of a spec merges and its build ticket is due.
---

A spec is **bulletproof** when a hostile, careful reader finds no gap: every rule is falsifiable, every combination has an outcome, every figure has a formula, every sentence has a source. It is also no longer than that needs: a case that one rule already answers gets no row of its own. Reviewers on real spec pull requests found ~160 defects that the author could have found alone. This skill moves that work before the push.

The loop: **ground → grid → slice → draft → red-team → grill → apply → repeat → gate**. Nothing leaves the machine until the gate.

When review comments arrive on a spec that is already pushed, go to [`REVIEW-REPLIES.md`](REVIEW-REPLIES.md) instead.

## 1. Ground

Read the sources of truth before writing a line: the project context, the glossary, every sibling spec that touches this feature, the ticket, the current design of each screen, and the code the feature reads or changes. Read the project's conventions for each mechanism a rule touches (in an Argus project, `.argus/conventions.md`). Look up facts yourself; put only decisions to the user.

Keep a **ledger**: one line per fact, with its source (`file.md` + rule ID, `path/to/file.rb:42`, ticket ID, design frame, or "user, <date>"). Claims about current behaviour, limits and lists come from the code or the provider, opened in this session. Cite a ticket, pull request or rule ID only after you open it: a roadmap or a summary is a lead, not a source. Read the Open Questions of every sibling spec too: a resolved one is a decision, and it binds this spec as a rule does. Read the decision tickets of the feature as well: a "Decisions taken" list on a ticket, or the decision map in a technical plan. A decision there binds this spec in the same way, until the spec records it.

Done when: every element of the design is in the ledger, and every statement you plan to make about the existing system has a source next to it.

## 2. Grid

Before any prose, build the **grid** the rules must cover:

- Actors × operations (open, view, add, update, remove). Open is each page that a bookmark or a second tab can reach, in each state of its record. Each cell is a story, out of scope with an owner, or refused by a rule.
- For each rule, each input × its states: present, absent, zero, at the boundary, stale, not yet computed, changed mid-session.
- For each figure shown: who sees it, the smallest group it is drawn from, and how often it changes.
- For each figure that reads more than one input, or more than one record: a **model**, built and run before any rule of that figure. See [`MODEL.md`](MODEL.md).
- For each **pattern**, a behaviour that more than one screen shows (a failed save, a leave dialog, an empty state): its **places**, every screen and state of this spec and of its siblings that shows it, in the design and in the built product.

Done when: every cell holds an outcome, an open Open Question with its **Until then** outcome, an out-of-scope line naming where it lives, or the ID of the net that covers it (step 4, the row test). Every pattern lists its places. Every model passes.

## 3. Slice

Cut the grid into vertical **slices**. Each slice is a part of the feature a team can build and a member can use alone: its own rules, edge cases and open questions, and later its own build ticket. The first slice is the smallest one with no open dependency.

- One concept stays in one spec file. The slices build that file up, one pull request each, stacked in order (in an Argus project: `gh stack`, trunk `develop`).
- A slice that waits on another spec, an open decision, a test or an unbuilt section goes last, so it holds back no other slice.
- A slice changes a sibling spec only by a pointer, a new place of a pattern, or a rationale. A new rule in a sibling spec that changes built behaviour is a pull request of its own, at the bottom of the stack. Its reviewers then read one change to the built product, not a feature around it. The lint reports more than three new rule rows in a sibling spec (`sibling-rule`).
- Changes to sibling specs and the glossary go in the slice that needs them.
- Each slice's pull request names its place in the title and in the first line of the body, such as "Slice 1 of 3".
- Search the tracker for every existing ticket of this feature, by the spec's name, its project and its key nouns. A teammate may have created one from a review comment. A slice that an existing ticket already covers reuses that ticket.

Done when: every grid cell belongs to exactly one slice, and each slice names what it depends on. The first slice depends on nothing. No slice duplicates an existing ticket.

## 4. Draft

Use the project's spec format (the one sibling specs follow; fall back to Overview, User Stories, Business Rules, Edge Cases, Open Questions). Write every line under the writing rules at the end of this file.

A spec that stores its rules as EARS requirements follows [`EARS.md`](EARS.md): the templates, the row format, the strict constraints, and what you can claim. Read it before you write or change a row of such a spec.

- Every sentence traces to the ledger or a user decision. A sentence with no source becomes an Open Question instead. This is **provenance**: the spec states only what someone decided.
- The spec states behaviour in the words of the product. A code fact (a path, a class, a method, a gem) stays in the ledger, the pull request body and the build ticket draft.
- A rule that records a decision keeps the scope of its source: the same nouns and the same qualifiers. "An amount in the total" does not become "an amount".
- Every rule is falsifiable: a reader can describe a case that breaks it.
- A pattern has one rule, in the spec that owns it, with an **Applies to** list of its places by screen and state. A place cites that rule and states only how it differs, with the reason. A change to the pattern then changes one row, and the list shows every place it reaches.
- A rule states what a user sees or a role decides. A mechanic that no user can observe, such as how an import runs or what a table stores, goes to the build ticket draft.
- **The row test.** A **net** is a rule that shows the user a result before it takes effect, and lets the user change it there: a review page before a confirm, a preview before a send. Name each net of the spec before you write a case. A case gets a row of its own only when one of these is true:
  1. No net covers it: the user cannot see the value, or cannot change it, before it takes effect. A row that the net itself needs, such as what the page shows beside a value, stays.
  2. It is a **guard** case. A wrong outcome shows a person's data to another person, acts with no consent, loses what the user entered (also when the user can see the loss), moves money, cannot be undone, or states a fact about a person that the person cannot see and change before another person sees it.
  3. A decision of the user in the ledger names this case itself, not only a rule that the case applies.

  Every other case is **left to the net**. Write no row for it, and put no question about it to the user. Record it once in the Open Questions, as a class and never as a list of instances: `Resolved (<date>) — <class of cases> gets no rule of its own; <net rule ID> gives the outcome.` Example of a class: "an amount that the user gives as a range". Each rule keeps one edge case as its example. Two rows that give the same response to inputs that differ only in the user's words are one row, with one example, also when a decision names both. A spec with no net keeps every case: the test then cuts nothing.
- A rule that asks for a mechanism the conventions do otherwise names that **convention override** in its rationale. The build ticket draft carries the exception.
- Every number carries its reason in the rationale: why this value and not half or double.
- Every computed figure has a formula, a tie rule, rounding, bounds and units, plus a worked example with real numbers under the rule.
- Every domain noun is a glossary term, defined before first use, with one meaning. A new term goes to the user as a proposal (term, definition, aliases, example) before it enters the spec. A glossary definition says what the term is in one or two sentences, not the conditions of a rule. It names the spec it comes from and cites no rule ID: "(executive-insights-radar)", not "(executive-insights-radar BR-16.4)". A term from several specs names each spec once. A rule ID or a copied condition goes stale when the rule changes.
- Name each step, slice and release by its place or by what it delivers, such as "the position step" or "the import on the profile page". A reader then follows the spec with no map of the numbers. A slice number belongs only in the pull request title, the branch and the ticket (step 3). A new step name is a glossary term. Its number becomes the alias once every spec uses the name; until then, the definition names the number.
- Every Edge Case cites the rule it applies; every Open Question follows the open-question rules at the end of this file.

Done when: the grid maps onto rule and edge-case IDs with no orphan cell, and no sentence lacks a ledger entry.

## 5. Red-team

Draft and red-team one slice at a time. Hand the draft to fresh subagents with no drafting context, so they read it as a reviewer does. Use the prompt in [`RED-TEAM.md`](RED-TEAM.md) and the classes in [`DEFECTS.md`](DEFECTS.md), one subagent per lens, in parallel (with no subagents available, run the lenses one after another in a clean pass):

- **Logic**: missing state, collision, two readings, formula, validation outcome, spare row.
- **Language and links**: term drift, ripple, missed place, overclaim, rule in rationale, ownership.
- **Outside world**: inference leak, design mismatch, code claim, source claim.
- **EARS**: no response. This lens reads only the rules and the edge cases.

Triage every finding into one verdict: **defect** (a **material** finding, as `RED-TEAM.md` defines it; fix or ask), **immaterial** (text form, an unlikely race, or a case left to a net; drop it, and record the class of a net case when no Open Question holds it), **tracked** (an Open Question already holds it; point to it), **design** (a design detail; note it for the designer), or **unsupported** (drop it, with the reason). Verify each defect yourself against the spec text before you keep it.

Write each pass into the **round log**, one line: the slice, the round, the kind of pass (full, changed rules, check), its lenses, the findings, and the defects still open. The gate reads this log.

Done when: every finding carries a verdict and every defect carries either a proposed edit or a question for the user.

## 6. Grill

Put each decision to the user, one at a time. For each question give, in plain words:

1. What the spec says now (quote it, with its rule ID).
2. A concrete example with a persona and real figures that shows the gap.
3. The options, with your recommendation first and its reason.

Wait for the answer before the next question. A decision that changes a computation or a refresh is a question of its own. An answer to a whole list, such as "all recommended", does not cover it: ask it again alone. Check each answer against the ledger and the sibling specs before you record it; a conflict becomes the next question.

Run each answer through the grid before you record it. This is the **consequence check**. Ask four things:

- Which figures use the decision?
- Which screens show it?
- Which inputs feed it, in every period, type and boundary value?
- What does a person using the app see between an edit and the next refresh?

Each gap becomes the next question. Check a decision that changes a computation or a refresh first: on one spec, two such decisions caused about 30 follow-up review comments. Record each answer as a rule edit or as a resolved Open Question: `Resolved (<date>) — <decision> (BR-n)`. An answer the user leaves open becomes an open Open Question under the rules below. An answer that blocks the first build stays in the grill.

Done when: every defect and every consequence-check gap has an answer or an Open Question.

## 7. Apply

Make the smallest edit that carries each decision; keep the surrounding sentences and the rationale, unless the decision changes the reason.

**An ID is permanent.** Never renumber or reuse a BR, EC or OQ ID: the plans, sibling specs and tickets cite it.

An ID is permanent from the merge that brings it to the trunk. Before that merge, a removed row is deleted, not retired, and its number stays unused. A changed row carries no "Changed (<date>)" note: the pull request holds the history.

- A removed rule keeps its row and its ID. Its rule cell reads `Retired (<date>): <reason>`, and names the successor ID when one exists. The rationale cell is empty. Example: `| BR-12 | Retired (3 Dec 2026): replaced by BR-30. | |`.
- A rule recast into several rules keeps its ID as the parent: BR-25 becomes BR-25.1, BR-25.2. A cite of BR-25 then covers each of them.
- A new rule takes the next free number of its kind.

Then run the **ripple** check: search the whole repository for each rule ID, term, alias and number the edit touched. Bring each reference into agreement. The search covers every spec, the glossary, the agent context, the app copy and the plans. In an Argus project, the agent context is `.argus/project.md`, and the copy is in `config/locales/`. A word that a change makes an alias needs this search most.

A search for words finds only rows that repeat the edit. A stale row often shares no word with it. So also check the **citations** of each changed rule, by meaning:

1. List every row that cites the changed rule, for example with `grep -n 'BR-17\b'` over the specs and the plans.
2. List every row that the changed rule cites.
3. Read each row against the new meaning. Bring each row that now says something else into agreement.

When the edit changes a rule in **another** spec, read that spec's rules on the same behaviour, not only the rows that cite the changed rule. Two specs can define one event two ways and share no ID: "the visit ends with a drafted change" in one, "the warning ends the visit" in another. Read each such rule against the new meaning, and bring both into agreement. When the changed rule states behaviour that is already built, read the code too: an exception the app already has is a rule the spec must state.

Then run the **diff check**: read the diff against the version before this step. Only the intended lines may change. Restore any lost line. A scripted edit, a merge and a conflict resolution lose lines most often.

Then run the **lint**: `python3 -I <this skill's folder>/spec_lint.py <spec>` from the repository root. It reports duplicate, dangling and out-of-order IDs, steps and slices named by number, code citations, missing paths, rules outside a table, changed rules that are too long, and rows that break the EARS form. It also reports each citation of the spec in the agent context and the plans that names no row, or a Retired row (`stale-cite`), each rule ID in the glossary (`glossary-cite`), and each open-question row of more than 80 words (`long-question`). It reports an alias of the glossary in a changed line (`alias-use`). Add `--base <trunk>` to check the IDs against the trunk: a row that left with no Retired row (`removed-id`), a Retired row or a "Changed" note for an ID that the trunk never held (`early-retired`, `changed-trail`), and new rule rows in a sibling spec (`sibling-rule`). Add `--all-cites` to check the citations of every spec. In a stack, add `--upper <branch>` for each higher slice and `--since <commit before your edit>`. Fix each report, or name it at the gate.

Then run the **trunk drift** check: fetch, then `python3 -I <this skill's folder>/trunk_drift.py --base <trunk> <each code path of the ledger>`. It lists each trunk commit since the branch was cut that touches a file of this change or a path of the ledger. Read each listed commit against the rules that state built behaviour. No output means the trunk left those files alone.

After a rebase, or when you take over commits from another session, re-read each commit. Check its content against the current spec and glossary. A patch that applies cleanly can still state an old decision.

Done when: every touched ID, term and number agrees with the edit. Every row that cites a changed rule, or that a changed rule cites, agrees with its new meaning. The diff check shows only the intended lines. Each commit that the trunk drift check lists is read.

## 8. Repeat

A **round** is one red-team pass on the changed rules, then one full pass, both with fresh subagents. The step 5 pass counts as round one. Count rounds per slice. Give the subagents the list of decisions taken since the last pass. Grill and apply again for any new defect.

Stop after three rounds that still find defects. Each round costs a full review, and a defect that survives three needs a user decision, not another pass. Put each such defect to the user. A defect that blocks the first build needs a decision. Any other defect can become an open Open Question with an owner, **Blocks** and **Until then**.

The cap limits full rounds. It does not exempt an edit from review. Every edit that will be pushed gets one **check pass**: a fresh subagent with the Logic and the Language and links lenses reads the changed rows and every row that cites them. A check pass on a fix reads only the rows that fix changed. A fix that applies an outcome the user already approved ends the batch; name it at the gate as unchecked. This holds after round three, and for every fix after the gate. A quick fix with no check pass is where reviewers find the next defect.

**A spec in review stays small.** When the rounds answer review comments on an open pull request, sort each material defect that no reviewer asked for by one test: does it break something once the pull request merges? Fix it in the pull request when, after the merge, two specs would state one behaviour two ways, a spec would contradict the built app, or the agent context or the glossary would be wrong. Otherwise the defect stays inside this spec and breaks nothing on the trunk: a minor edge, an older defect in a part this pull request does not touch. Collect such defects into one chore ticket of the spec for this pull request, after a search of the tracker for a ticket that covers them, and show its text at the gate. The ticket holds material defects only. The fix then waits for its turn, and no defect is lost. A tracked defect counts as tracked in the Done line below.

Done when: one full pass returns zero material defects (only immaterial, tracked, design or unsupported verdicts). After round three, done when the user has answered every defect left.

## 9. Gate

Enter the gate only when no open Open Question blocks the first build, and the round log holds the Done line of step 8 for this slice. With no such line, run the missing pass. When the user wants the gate now, name the missing pass in the first line of the gate.

Show the user the diff, the round log, each step that was skipped or cut short, the list of decisions taken (with dates), each class of cases left to a net, the open Open Questions with their **Blocks** and **Until then**, and the ticket drafts (build tickets, design tickets, notes on owning tickets). Then stop. Commit, push, open or update a pull request only after the user says so in plain words, for this change. Keep a spec pull request to documents, and run no setup that changes dependencies; a code or copy change the spec implies goes to a follow-up ticket.

Done when: the user has said go, revise or stop for this diff. On go, commit and push. On revise, return to step 7.

Tickets come after the spec. Create or update a ticket (a build ticket, a design ticket, or a note on an owning ticket) only after the spec pull request is merged. Use the drafts kept at the gate.

A build ticket comes after its design. A slice with a design ticket gets its build ticket only after the design pull request of that ticket is merged. A slice with no design ticket gets its build ticket when the spec pull request is merged.

- Start from the gate draft. Bring it into agreement with the merged design: the design decides the screens and the words, and the build ticket adds no new decision.
- Link the build ticket to the design ticket, the merged design pull request, the spec and its rule IDs.
- A design ticket or a build ticket that changes a pattern carries its **places table**: one row for each place (screen and state), with its status: `in this ticket`, `in <ticket ID>`, `not built`, or `different on purpose` with the spec rule that says so. Build the table from the Applies to list, then search the design and the code for the pattern's component, copy and behaviour. A place found there that the list lacks is a missed place: add it to the table, and fix the spec.
- When you work on a feature, check each of its design tickets. A design ticket with a merged pull request and no build ticket gets one. This keeps every slice moving from spec to design to build.

A **design sync** is the exception to "tickets come after the spec". When a merged design changes a rule and the design ticket records that the PM accepted the change (its **spec delta**), open the sync pull request and create the build tickets at the same time. The tickets follow the design and cite the rule IDs of the sync pull request. The sync pull request merges before any build pull request of those tickets enters review. A change with no recorded acceptance is a decision: change the spec, or fix the design.

**Ticket layout.** The engineer reads a ticket from top to bottom, with no map of numbers. Write each ticket for that reader.

- **A story holds its own acceptance criteria.** When a build ticket is split into stories (sub-issues), write the full text of each criterion in the story that builds it, numbered from 1. Never write "AC 4 of <parent>": the engineer must not open a second ticket to learn what to build. A criterion that two stories share is split into its sentences, and each story gets its own sentences.
- **The parent is a short hub.** It keeps the Why, one table (story, what the member gets, size), the build order, the release condition, the design links, the technical considerations that more than one story shares, the dependencies and the spec. It has no list of acceptance criteria.
- **The hub's Spec section is the scope.** It lists every rule ID of the slice, as IDs and ranges. Each ID in it is built by a story criterion, or listed in a "Later" row of the story table. A story's Business Rules list holds only IDs that its own criteria cite.
- **The release condition names its switch and its hold.** Name the story that makes the slice reachable, and what keeps it out of production until then. When each story is safe to release alone, write "each story releases alone".
- **Write the order as a numbered list**, one step for each line, not as a paragraph. Example: "1. WEB-312 first. 2. Then WEB-321 and WEB-314, in any order."
- **A link to a ticket shows only its ID.** Write a plain Markdown link, `[WEB-312](<ticket URL>)`. In Linear, the rich mention (`<issue … />`, or a pasted URL) shows the full title of the ticket, and a line of three titles cannot be read. The title belongs in the table, in its own column, when the reader needs it.
- **Before you post**, write the hub and each story to a file and run `ticket_lint.py <spec> <hub> <stories>`. It reports a scope rule that no story builds, a listed rule that no criterion cites, a stale cite, a pointer to another ticket's criterion, a rich mention and a hub with no release switch. Then read each ticket as it shows in the tracker, once from top to bottom.
- **Red-team the tickets** before you post them, as the spec was (step 8): one full pass with the lenses of [`RED-TEAM.md`](RED-TEAM.md) and the Engineer lens, on the hub and every story, against the spec and the merged design. A fix gets a check pass.

Done when: `ticket_lint.py` prints nothing, and one full pass on the tickets returns zero material defects. Show the round log of the tickets with the drafts.

## Open Questions

An open question is a hole a reviewer can attack, so each one is either closed or **fenced**.

- **Resolved**: every grill decision is recorded as `Resolved (<date>) — <decision> (BR-n)`, naming the options set aside when they matter. It keeps the question from being reopened.
- **Open**: each carries an owner (a role, never a person), **Blocks** (the first build, a named later spec or ticket, or nothing) and **Until then** (the behaviour this spec states meanwhile, as a rule ID). A fenced question leaves no grid cell empty.
- **Blocks the first build**: such a question stays in the grill until it is decided; it never reaches the gate as open.
- **A pointer is not a fence**: a rule that hands a case to a ticket or a later spec still needs an open Open Question row with **Blocks** and **Until then**. Otherwise an engineer who builds from the spec finds no state for that case.
- **A test is not a rule**: a question that waits for a test, a spike or a study states its pass condition in two sentences or fewer, and names the ticket of the test. The procedure of the test goes to the draft of that ticket. The lint reports a longer question (`long-question`).
- **Owned elsewhere**: a question a later spec owns is a pointer to that spec's ticket. At the gate, draft a note for that ticket. Post the note after the spec pull request is merged.

## Writing

Every text this skill produces follows Simplified Technical English (ASD-STE100): the chat with the user, the spec, its glossary rows, ADRs, the replies, the commit messages, the pull request text, the ticket drafts, and every report, a subagent's report included. Quoted text stays as written.

- Use the active voice and simple tenses: present, past and future.
- Give one idea in each sentence, in 20 words or fewer. Keep paragraphs to six sentences or fewer.
- Use the same word for the same idea every time. Use plain words: no idiom, slang, metaphor or jargon.
- **Describe**: say what a thing does, what it costs, and what it cannot do. Leave praise and blame out.
- Define a term before its second use. Take domain words from the project glossary, and read it before naming a domain concept.
- Keep technical items exact: file paths, rule IDs, identifiers, commands, numbers, prices and quoted text.
- Spell as the project spells. In an Argus project that is British English (Copy constraints in `.argus/project.md`).
- Name the noun again when a pronoun could point to two nouns. After "the tickets" and "the team", write "the tickets", not "them".
- Text a person reads in the app also follows the project's copy rules. In a spec, write the rule the copy must meet; the exact words are the design's call.
- **Outcome, not presentation.** A rule states what the user can do, see or get, and what the platform stores, limits or refuses. How the screen shows it is a **design slot**: write "the design decides" in place of a label, a toast, the controls on a step, the focus or the placement. Example: "After a save, the user can see that it went through. The design decides how." Not: "The next step shows a toast." The design comes after the spec, so a fixed presentation becomes a contradiction to sync later. A presentation detail becomes a rule only when it carries a decision: a Legal line, a word from the glossary, or an accessibility need.

In an Argus project: the glossary is `docs/glossary.md`, and a new term goes through the term-lifecycle flow before it enters the spec. The copy rules are the Copy constraints in `.argus/project.md`. Specs live in `docs/specs/`. A table cell (a rule, a rationale, an edge case, an open question) obeys the same sentence rules as prose. The reason of a rule goes in the Rationale cell.
