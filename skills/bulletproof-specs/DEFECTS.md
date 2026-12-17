# Defect classes

The classes reviewers raised on real spec pull requests, largest first. Each has its leading word, what it looks like, the self-check that catches it, and an example of the shape.

A finding of any class is a defect only when it is material (`RED-TEAM.md`, Material).

## Code claim

A statement about current behaviour, limits, callers, cited rule numbers or cited tickets that nobody checked at its source.

- Check: did you open the code for each claim about the existing system, and the ticket or spec for each ID you cite? In the ledger, cite the declaration, key or method (`my_profiles.show.work_email`, `Member#city_must_be_enabled`) or the ID's title, not a line number: line numbers go stale. Does a column, flag or mechanism the rule adds already exist under another name? Does a resolved open question in a sibling spec, or a decision on a ticket, already decide the point? Does a rule that records a decision keep its nouns and qualifiers?
- Shape: "Only one policy calls that predicate." / "The ticket decided to leave out a package with a no-rate amount in its total; the rule leaves out any no-rate amount, allowances included." / "The rule treats 20 days as a full month; the field accepts 23." / "The rule adds a `removed` flag; `cities.enabled` already does that."

## Missing state

A rule set gives no outcome for one combination of inputs, or for a gap in time.

- Check: list every input of each rule, including absent, zero, stale and not yet computed. Does every combination have a stated outcome? What does the user see between an event and the next refresh? When an import, a merge or a migration changes a value, not the user, what else moves (a last-updated date, a notice)?
- Shape: "With no package and no headline position at all, does the panel show four empty parts or disappear?" / "A city merge moves a member to another city. Does the profile's last-updated date move?"

## Collision

Two rules replace, hide or reorder the same element and can both be true at once, with no precedence.

- Check: for each pair of rules that act on the same element, can both apply? Which wins, and does the text say so?
- Shape: "Rule 2 says no field is mandatory; the field table marks three as required. Which does an engineer validate?"

## Two readings

A phrase reads two ways: a time window, a quantifier (none, each, all, once), "replaces", "after".

- Check: write the boundary case for each window and quantifier. Does the text give exactly one result on a named date?
- Shape: "'The last 12 months' — twelve months ending with this one, or this month plus the twelve before it?" / "'none carries any of the three' or 'none carries all three'?"

## Term drift

One word for two ideas, a synonym for a glossary term, a word used before it is defined, or a word that differs from the label users see elsewhere in the product.

- Check: is each domain noun in the glossary, defined before first use, used with one meaning, and the same as the visible labels in the rest of the product and the codebase?
- Shape: "'Band' means a stretch of the chart, then the precision the cohort allows, in the same sentence." / "'Role' already means member, consultant or principal." / "'Total compensation' means pay as paid in one panel and adjusted pay in another."

## Formula

A computed figure lacks its formula, base, tie rule, method, rounding or cap; or a number appears with no reason.

- Check: does a worked example with real numbers reproduce each figure? Does the model (`MODEL.md`) give the same result as the rule for that example, and for each state of each input? For each threshold, cap, window or floor: why this value and not half or double? What can the data actually resolve at the smallest group size? What unit does each count count (names or cities, rows or people)? Does each comparison use one basis on both sides: as paid or adjusted (for example, annualised), gross or net, one currency, one date?
- Shape: "Which base does a months-of-base bonus multiply?" / "The part reads '50% below median': the member's amount is as paid, but the median uses adjusted amounts." / "With 34 members, neighbouring totals are 3 percentile points apart, so 'a couple of points' is finer than the cohort resolves."

## Inference leak

A figure lets a curious or hostile user derive one person's data: at the smallest allowed group, by comparing views over time, by editing their own data repeatedly, or by combining fields that each look anonymous.

- Check: take the smallest group the rules allow and a user who knows one peer or controls their own entries. What can they compute? Does an "anonymised" row still name one person?
- Shape: "In a cohort of ten, P90 is the ninth-highest total; a member who knows the top earner learns the next one's pay to within a few thousand." / "Job title + company + city still names one person."

## Design mismatch

The spec and the current design disagree: an element with no rule, a rule with no element, a label in different words.

- Check: walk every element of every frame. Does each map to a rule? Does each rule have an element? Do the labels match the spec's words? Record the spec as the decision; list design changes for the designer.
- Shape: "The design draws one column per pay band with a count above it; the spec says nothing of counts."

## Ripple

An edit changed a rule, term or number, and another rule, edge case, open question or sibling spec still says the old thing.

- Check: after each edit, search the whole repository for each touched ID, term, alias and number. Include the specs, glossary, agent context, app copy and plans. Search the open pull requests too: when another one edits the same row, say which merges first and what the second must carry. Does the pull request body list the same IDs as the diff? Does every hit agree? Does a sentence the edit extended still agree with its own start? Then list every row that cites each changed rule, and every row the changed rule cites. Does each row still agree with the new meaning, also where it shares no word with the edit?
- Shape: "OQ-16 still says 'no package is left out', but BR-17 now leaves one out." / "EC-2 still says 'the next time Home loads'." / "The compensation spec's OQ-13 still gives the old formula." / "The glossary drops 'Firm principal' as an alias, but compensation BR-1 still uses it." / "The follow-up pull request still says 'pointing those lines here is a follow-up'." / "Two open pull requests both rewrite BR-5."

## Missed place

A rule states or changes a pattern, a behaviour that more than one screen shows, and a place that shows the pattern is missing from its Applies to list, or still states the old behaviour in its own words.

- Check: name the pattern of each changed rule. Search every spec, the design and the built screens for its component, its copy and its behaviour. Is each place in the Applies to list? Does each place cite the pattern rule, and state only how it differs, with the reason?
- Shape: "BR-61 changes the failed save on the add page, but the edit page and the review page show the same failure and are not in its Applies to list." / "EC-30 repeats the leave dialog in its own words instead of citing BR-12."

## Convention override

A rule asks for a mechanism that the project's conventions do otherwise, and the spec does not say so. A builder who copies the closest sibling follows the convention and breaks the rule.

- Check: for each mechanism a rule asks for (deletion, caching, headers, storage, a refused save), what do the conventions file and the closest sibling's code do? Where they differ, does the rationale name the override, and does the build ticket draft carry the exception? Does the pull request edit a file the conventions freeze, such as a merged plan above its deviations?
- Shape: "The rule hard-deletes a record; the conventions soft-delete every record a user can see." / "The rule keeps a page out of the client page cache; the conventions cache every page of that kind."

## Source claim

An external provider, standard or fixed list is assumed to cover what the spec needs.

- Check: what does the source really cover, and which of its files holds each field? When does it update, what happens on its failure days, and what happens to stored values when the list changes? What does its licence require (credit, share-alike)?
- Shape: "That provider covers about 30 currencies." / "The language standard has one code for Chinese." / "No rates are published on weekends." / "`cities500` holds no province names; `admin1CodesASCII.txt` does."

## Overclaim

A rationale says "because", "always", "cannot" or "can fix it themselves", and one allowed case makes it false.

- Check: is each rationale true for every case the rules allow?
- Shape: "'The member can fix each of these', which is false for a member who knows only their net pay."

## Rule in rationale

A rationale cell states a behaviour, an exception or a case that no rule row states. A tester reads the rule column, so the behaviour has no test.

- Check: read each rationale sentence alone. Does it say what the system does, or name a case where the rule does not hold? Is that behaviour or case also in a rule row? A rationale gives the reason of its row, and nothing a test needs.
- Shape: "The rationale says 'A cancel then opens a new visit with the same opener', and no row does." / "The row says no axis gets a level above the recorded facts; the one exception stands only in its rationale."

## Validation outcome

A refused input, or a choice the system drops or replaces, with no statement of what is saved, what is not saved, and where the user sees why.

- Check: for each refusal and each fallback, does the spec state the saved state and where the message shows?
- Shape: "Does the rest of the position save with that one field left empty?" / "The member picks THB and Home shows SGD, with nothing on the page saying why."

## Spare row

A row for a case that the row test leaves to a net (`SKILL.md` step 4), or a row that repeats the response of another row for other words of the user.

- Check: for each edge case and each rule on a single input, does the outcome say only that the user sees the result and changes it? Does a second row give the same response? Is the case no guard case, and does no decision of the user name it?
- Shape: "Six edge cases end with 'the member changes the value on the review page'; the rule of that page already says so." / "Two rows show a value beside the words it came from, one for a typed number and one for a number in words."

## No response

A rule sentence states a constraint or a state, and no response of the system. The builder then decides what the user sees.

- Check: recast each rule sentence as EARS, in your report and never in the spec: "When <trigger>", "While <state>" or "If <unwanted case>", then "the <system> shall <response>". Report each sentence that lacks a system or a response. For each While and each If, find the rule for the opposite state or case. For each trigger on a record, find the response to the other operations on that record: open, save, remove. A sentence that defines a term, or that tells the user how to pick a value, has no EARS form: count it and move on. Print the recast only for a sentence you report; a recast line can exceed 20 words. Count the sentences in each pattern. The counts add up to the sentences you read.
- Shape: "'None excludes the other values.' What does the system do with a save that holds both?" / "'While they hold 4, the section offers no add.' Does the section offer one at 3?" / "The rule covers a save of a removed record, and not the opening of its edit page." / "'The radar may use the facts.' A permission states no response; which spec decides?" / "Four rules stand in a paragraph above the table, with no ID."

## EARS form

Only for a recast into EARS requirements (`EARS.md`), where the form is the work. A row carries an EARS label and does not have the EARS form, or the form hides what the rule needs.

- Check: read each row with an EARS pattern against constraints 7 to 11 of `EARS.md`, and each Definition and Permission row against "Rows that are not EARS". Does a Ubiquitous row hold only after an event or in a state? Does a When clause hold a state, or a While clause an event or a state of the document? Does an If name a normal, wanted case? Does the response join two things, or name nothing that a tester can observe? Does a Definition row state a behaviour? When the spec is a recast, compare each source sentence with its rows: the same nouns, qualifiers, bounds and cites.
- Shape: "'The platform shall count the kept statements and save the add in one step.' The row hides its trigger, the add." / "'While no rule of this spec says so' is a state of the document." / "'If a save holds no edit' is a normal case, so it takes When." / "'When the radar compares change types, themes or facts' covers three cases; the source rule covers each comparison." / "'None excludes the other values' was lost in the recast."

## Ownership

A rule owned by two specs (copies that drift), an operation in no story, a deferral with no owner, a first-build list that misses a part.

- Check: is each rule owned by exactly one spec? Does every operation (view, add, update, remove) appear in a story? Does every deferral name its owner or ticket? Does a rule that hands a case to a ticket also have an open Open Question row with **Blocks** and **Until then**? Is each promise made in a review reply also in the spec or a ticket? Is any open Open Question already answered by a rule? Does a glossary entry cite a rule ID, or copy the conditions of a rule, where it should name only its spec?
- Shape: "The picker is written in two specs." / "BR-34 says 'WEB-246 settles what they see', and no Open Question gives a state until then." / "A backlog cut story by story leaves removing a pick in no ticket." / "The glossary restates the conditions of BR-24 and misses a later change to them." / "Only a review reply says the import reports dropped cities."
