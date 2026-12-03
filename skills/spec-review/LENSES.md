# Lenses

Six lenses: a subagent each on the full tier, a clean pass each on the light tier. UX runs only when the PR changes what a user sees on a screen. Every lens reads the same inputs and returns the same finding shape; only its question differs.

## Models

On the full tier, spawn Letter, Figures, Ripple and Claims with `model: sonnet`: their work is search, compare and arithmetic. Reason and UX keep the session's model, because they judge what a reader can infer.

## Prompt

Send each subagent this, with `<lens>` replaced by one section below:

> You review a design pull request in `<owner>/<repo>` against the spec it builds. You find defects; you change no file.
>
> Inputs: the pinned spec `<spec.md>`, the ledger `<ledger.md>` (every spec row split into atoms, each with its Element, Reason and trace to `file:line`), the diff `<pr.diff>`, and the changed files in full at the head SHA under `<files/>`. Atoms marked not reviewed are outside this PR. Read lines from the files on disk with `grep -n`, `sed -n` or `awk`, never through `echo "$var"`.
>
> `<lens>`
>
> A defect already listed in `<known-findings.md>` is cited as "from #n" in one line, not derived again.
>
> Your final message is the report, at most 400 words, plus the Ripple lens's places tables: one table row per finding (atom ID, `file:line`, the spec's words in 15 words or fewer, what the page does, the evidence a reader can check, a suggested fix), then one `Checked:` line with the atom IDs you checked. Cite only what you opened in these files. With no finding, the table is "nothing found". The repo's own markup and coding conventions belong to another review; leave them out.

## Letter

Does each traced element meet its atoms word for word?

- Text, labels, order, presence. Formats: the currency code, the rounding, the unit, the period and the basis.
- Atoms of absence ("no action", "no P90", "no margin"): search the whole element for the absent thing, including hover readouts, `aria-label`s, comments and `data-*` attributes.
- Links and controls reach the destination the atom names.
- An `aria-label` says what the visible text says.

## Reason

For each traced atom with a Reason: can a reader of the page reach what the Reason protects against by another route?

- A count recovered from bar heights and a stated group size; an extreme from the axis extent; one person from a combination of shown facts; a tie from a rounded rank and the group size; precision implied by the digits shown.
- Name the page fact that opens the route and the spec sentence it defeats.
- When the letter holds and the Reason fails, give both cures, one in the design and one in the spec, and leave the choice to the owner.

## Figures

Recompute every figure the page derives from other drawn data, with `python3 -I -c`, and show each computation beside the drawn value.

- Sums against stated totals, counts against the group size, "N more" against a threshold.
- Percentiles and ranks by the spec's formula and its tie rule; check that each drawn value can occur at all for the stated size.
- Positions on a scale: value to coordinate, and back.
- Rounding and currency conversion by the spec's rules.
- Every sample state the page offers, not only the default one.
- A spec worked example gives expected values. When the page reuses a spec figure, check that the rest of the drawing agrees with it.

## Ripple

The PR changes a rule, a guide sentence, a token, an icon or a component. What else in the repo now contradicts that change, or the atoms it implements, while the PR neither changes it nor notes it as deferred?

- Search the component library, every screen or prototype, any gallery or index of states, and the paired rule change, for the old wording, the old rule name, the old icon.
- Check the elements the screen will use, from the trace, against the spec even where the diff does not touch them.
- When the PR changes a **pattern**, a behaviour that more than one screen shows (a failed save, a leave dialog, an empty state), list its **places**: every screen and state in every prototype, the component library and the gallery that shows it. Find them by the pattern's component, class, hook and copy, and by the spec rule that states it and its Applies to list. Return a places table, one row per place: the place (screen and state), `file:line`, and its status: `changed here`, `deferred` (the PR body names it with a ticket), `different` (a spec rule states the difference) or `left out`. Each `left out` row is a finding.

## Claims

Is everything the PR says about itself true in the diff? Leave conformance to Letter and arithmetic to Figures.

- Each claim in the PR body, the commit messages and the changelog entries ("follows BR-14", "now in step", "answers OQ-21", "unchanged") is visible in the diff.
- Each open question the PR answers, or builds on, is named for the spec owner.
- Name every unsourced element and every gap from the trace.

## UX

Look at the screen as its user would. Can they read it, act on it, and draw the right conclusion?

- **Render** every review state the PR adds or changes, in each appearance and at each width the project or the ticket names (at least a desktop, a tablet and a phone width), beside the same state on the base branch. Use the repo's screenshot tool when it has one. Otherwise run headless Chrome against a local http server, with the page's CSS and fonts loaded, and put phone widths in an iframe, because Chrome keeps a window at 500 px or more.
- **One image per state.** Join each state's widths, head beside base, into one contact sheet, and open only the sheets. Every opened image stays in context for each later turn.
- Hierarchy: the user's result or task reads first, and each note reads as part of the figure it qualifies.
- Each message says what is needed, where, and how to act, next to the control it names.
- Spacing, alignment and wrapping at each width; nothing clipped, and no phrase split across lines into the opposite meaning.
- The same idea carries the same words and pattern across the screens of the flow.
- Phrase each finding as a user scenario, and give the contact sheet path as its evidence.
