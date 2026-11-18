#!/usr/bin/env python3
"""Check a spec file for the mistakes a script can find.

Usage: python3 -I spec_lint.py <spec.md> [--upper REF ...] [--since REF]
                              [--repo-path PATH] [--rules-only] [--ears-count]

Run it from the repository root. It reports:

- duplicate: one ID (BR-1, EC-3, OQ-21) heads two table rows.
- dangling: a row cites an ID of this spec that no row defines.
- line-cite: a code citation carries a line number (`app/x.rb:25`),
  which goes stale; name the declaration or the key instead.
- missing-path: a cited path does not exist in the working tree.
- code-cite: a line added or changed since --since names code: a file
  that is not a document (`app/x.rb`), a class (`A::B`), a method
  (`A#b`) or, in a rule, edge-case or open-question row, an identifier
  (`touch_profile`). State the behaviour; the code fact goes to the
  ledger, the pull request body and the build ticket.
- orphan-rule: a line added or changed since --since stands under a
  rule category and outside its table, so it has no ID. Give it a row.
- out-of-order: an ID heads a row after a higher ID of its kind
  (BR-118 above BR-16). A spec whose slices keep numbers stable says
  "Numbers are stable across slices", and then this check is skipped.
- long-rule: a rule cell holds more than 5 sentences; split the rule.
- long-sentence: a sentence in a rule cell has more than 20 words.
  Both size checks read only the rows added or changed since --since.
- numbered-name: a line added or changed since --since names a step
  or a slice by its number ("step 1", "slice 2"); name it by its place
  or by what it delivers.
- ears-pattern: a requirement row with a Pattern cell (an EARS spec)
  breaks a constraint of EARS.md that a script can test. The label
  agrees with the keywords: Event needs **When**, State **While**,
  Unwanted **If** and **then**, Optional **Where**, Complex two or more
  of these, Ubiquitous none. A Definition or a Permission row holds
  no **shall**. Each other row is one sentence with one **shall**. It
  starts with "The" or with a keyword, and one "the <system>" stands
  directly before **shall**. The row holds no "unless", "until",
  "only when" or "only if": a condition stands in a keyword clause.
  The trigger of a **When** clause is no action of the system itself.
- upstack: with --upper, an ID that this file added since --since
  (default HEAD) heads a different row in a higher slice of the stack.
  --repo-path names the file in git when <spec.md> is a copy.

--ears-count prints the number of rows in each pattern, and the share of
rows that are EARS, then stops. Quote these counts when you say that a
spec is in EARS.

--rules-only prints each rule (ID, rule cell), each edge case (ID,
scenario => outcome) and each line that orphan-rule finds, then stops.
It also prints the out-of-scope list and each open question that is
open, so a reviewer can tell a gap from a point that the spec hands on.
It gives a reviewer the rules with no rationale.

In an EARS spec, a rule can hold more than one requirement: BR-17.1,
BR-17.2. A cite of BR-17 then covers each of them. A sentence in such
a row can hold 30 words, because the EARS clauses add words.

An ID cited after a spec name ("user-accounts BR-5", "billing
OQ-11": a hyphenated word, a sibling spec file, or "its BR-42") belongs to that
spec and is not checked here. Exit status 1
when anything is reported.
"""
import os
import re
import subprocess
import sys

ROW = re.compile(r"^\|\s*([A-Z]{2,4}-\d+(?:\.\d+)?)\s*\|")
CITE = re.compile(r"(?<![\w-])((?:BR|EC|OQ)-\d+(?:\.\d+)?)\b")
EXTERNAL = re.compile(r"(?<![\w-])([A-Za-z][a-z-]*)\s+(?:BR|EC|OQ)-\d+\s*$")
CODE = re.compile(r"`([\w./-]+\.[a-z]{1,5})(:\d+(?:-\d+)?)?`")
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"`(])")
STABLE = "Numbers are stable across slices"
NUMBERED = re.compile(r"\b(?:steps?|slices?)\s+\d+\b", re.I)
MAX_SENTENCES, MAX_WORDS, MAX_WORDS_EARS = 5, 20, 30
KEYWORDS = ("when", "while", "if", "where")
HIDDEN = re.compile(r"\b(unless|until|only when|only if)\b", re.I)
PATTERNS = {"Ubiquitous": set(), "Event": {"when"}, "State": {"while"},
            "Unwanted": {"if"}, "Optional": {"where"}, "Complex": None,
            "Definition": None, "Permission": None}
TICK = re.compile(r"`([^`\n]+)`")
CODE_FILE = re.compile(r"^[\w./-]+\.(?:rb|rake|erb|js|ts|tsx|py|sh|sql|css|html|yml|yaml|json|toml|lock)(?::\d+(?:-\d+)?)?$")
CODE_NAME = re.compile(r"\w::\w|\w#\w")
RULES_H2 = re.compile(r"^##\s+(?:Business Rules|Requirements)\b", re.I)


def cells_of(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def rule_cell(cells):
    """The rule text: the cell after the ID, or after the Pattern cell."""
    if len(cells) > 2 and cells[1] in PATTERNS:
        return cells[2]
    return cells[1] if len(cells) > 1 else ""


def rows(text):
    found = {}
    for n, line in enumerate(text.splitlines(), 1):
        m = ROW.match(line)
        if m:
            found.setdefault(m.group(1), []).append((n, rule_cell(cells_of(line))))
    return found


def ears(text):
    """Requirement rows whose Pattern label and keywords do not agree."""
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        m = ROW.match(line)
        cells = cells_of(line)
        if not m or len(cells) < 3 or cells[1] not in PATTERNS:
            continue
        label, rule = cells[1], cells[2]
        bold = [w.lower() for w in re.findall(r"\*\*(\w+)\*\*", rule)]
        keys = {w for w in bold if w in KEYWORDS}
        if label in ("Definition", "Permission"):
            if "shall" in bold:
                found.append((n, m.group(1), f"{label} holds **shall**"))
            continue
        if bold.count("shall") != 1:
            found.append((n, m.group(1), f"{bold.count('shall')} **shall**, not one"))
        if len([x for x in SENTENCE.split(rule) if x.strip()]) > 1:
            found.append((n, m.group(1), "more than one sentence"))
        if not re.match(r"The |\*\*(?:When|While|If|Where)\*\* ", rule):
            found.append((n, m.group(1), "starts with no \"The\" and no keyword"))
        subject = re.search(r"(?:^The|, the|\*\*then\*\* the) ([\w' -]+) \*\*shall\*\*", rule)
        if not subject:
            found.append((n, m.group(1), "no \"the <system>\" directly before **shall**"))
        elif " and the " in subject.group(1):
            found.append((n, m.group(1), "two systems before **shall**"))
        for word in HIDDEN.findall(rule):
            found.append((n, m.group(1), f"\"{word.lower()}\" hides a condition"))
        trigger = re.search(r"\*\*when\*\* the ([\w' -]+?) ", rule, re.I)
        if subject and trigger and subject.group(1).startswith(trigger.group(1)):
            found.append((n, m.group(1), "the trigger is an action of the system itself"))
        if "if" in keys and "then" not in bold:
            found.append((n, m.group(1), "**If** with no **then**"))
        if label == "Complex":
            if len(keys) < 2:
                found.append((n, m.group(1), "Complex needs two keywords"))
        elif keys != PATTERNS[label]:
            found.append((n, m.group(1), f"{label} holds {', '.join(sorted(keys)) or 'no keyword'}"))
    return found


def orphans(text):
    """Prose lines under a rule category (an h3 of the rules section)."""
    found, in_rules, category, fence = [], False, False, False
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            fence = not fence
        elif line.startswith("## "):
            in_rules, category = bool(RULES_H2.match(line)), False
        elif in_rules and line.startswith("### "):
            category = True
        elif (in_rules and category and not fence and line.strip()
              and not line.lstrip().startswith(("|", "#", "<!--"))):
            found.append((n, line.strip()))
    return found


def ears_count(text):
    count = {}
    for line in text.splitlines():
        cells = cells_of(line)
        if ROW.match(line) and len(cells) > 2 and cells[1] in PATTERNS:
            count[cells[1]] = count.get(cells[1], 0) + 1
    plain = sum(v for k, v in count.items() if k in ("Definition", "Permission"))
    total = sum(count.values())
    print(f"EARS rows: {total - plain} of {total}")
    for k in PATTERNS:
        if k in count:
            print(f"  {k}: {count[k]}")


def rules_only(text):
    loose = dict(orphans(text))
    out_of_scope = False
    for n, line in enumerate(text.splitlines(), 1):
        m = ROW.match(line)
        cells = cells_of(line)
        if line.startswith("#") or (out_of_scope and line.strip()
                                    and not line.lstrip().startswith("-")):
            out_of_scope = False
        if line.lower().startswith("out of scope"):
            out_of_scope = True
        elif out_of_scope and line.lstrip().startswith("-"):
            print(f"(out of scope)\t{line.lstrip('- ').strip()}")
        elif (m and m.group(1).startswith("OQ-") and len(cells) > 3
              and cells[3].startswith("Open")):
            print(f"{m.group(1)}\t{cells[1]} => {cells[3]}")
        elif m and m.group(1).startswith("BR-"):
            print(f"{m.group(1)}\t{rule_cell(cells)}")
        elif m and m.group(1).startswith("EC-") and len(cells) > 2:
            print(f"{m.group(1)}\t{cells[1]} => {cells[2]}")
        elif n in loose:
            print(f"(no ID, line {n})\t{loose[n]}")


def is_spec(word, specs):
    word = word.lower()
    return word == "its" or "-" in word or os.path.exists(os.path.join(specs, word + ".md"))


def git_show(ref, path):
    out = subprocess.run(["git", "show", f"{ref}:{path}"],
                         capture_output=True, text=True)
    return out.stdout if out.returncode == 0 else ""


def main(argv):
    path, upper, since, repo_path, only, count = None, [], "HEAD", None, False, False
    args = iter(argv)
    for a in args:
        if a == "--upper":
            upper.append(next(args))
        elif a == "--since":
            since = next(args)
        elif a == "--repo-path":
            repo_path = next(args)
        elif a == "--rules-only":
            only = True
        elif a == "--ears-count":
            count = True
        else:
            path = a
    if not path:
        sys.exit(__doc__)
    text = open(path, encoding="utf-8").read()
    if only or count:
        (rules_only if only else ears_count)(text)
        sys.exit(0)
    specs = os.path.dirname(repo_path or path)
    defined = rows(text)
    parents = {i.split(".")[0] for i in defined}
    patterned = {m.group(1) for line in text.splitlines()
                 if (m := ROW.match(line)) and len(c := cells_of(line)) > 2 and c[1] in PATTERNS}
    report = []

    for id_, places in defined.items():
        if len(places) > 1:
            report.append(f"duplicate {id_}: lines {', '.join(str(n) for n, _ in places)}")

    if STABLE not in text:
        last = {}
        for id_, places in sorted(defined.items(), key=lambda kv: kv[1][0][0]):
            kind, num = id_.split("-")
            prev = last.get(kind)
            order = lambda x: [int(p) for p in x.split(".")]
            if prev and order(num) < order(prev.split("-")[1]):
                report.append(f"out-of-order {prev}: line {defined[prev][0][0]}, above {id_}")
            last[kind] = id_

    before = rows(git_show(since, repo_path or path))
    for id_, places in defined.items():
        n, cell = places[0]
        if id_ in before and before[id_][0][1] == cell:
            continue
        sentences = [x for x in SENTENCE.split(cell) if x.strip()]
        if len(sentences) > MAX_SENTENCES:
            report.append(f"long-rule {id_}: line {n}, {len(sentences)} sentences")
        limit = MAX_WORDS_EARS if id_ in patterned else MAX_WORDS
        for x in sentences:
            if len(x.split()) > limit:
                report.append(f"long-sentence {id_}: line {n}, {len(x.split())} words: {x[:50]}...")

    old_lines = set(git_show(since, repo_path or path).splitlines())
    for n, line in enumerate(text.splitlines(), 1):
        if line not in old_lines:
            for m in NUMBERED.finditer(line):
                report.append(f"numbered-name \"{m.group(0)}\": line {n}")
            for m in TICK.finditer(line):
                name = m.group(1)
                if (CODE_FILE.match(name) or CODE_NAME.search(name)
                        or ("_" in name and ROW.match(line))):
                    report.append(f"code-cite {name}: line {n}")
        for m in CITE.finditer(line):
            ext = EXTERNAL.search(line[:m.end()])
            if ext and is_spec(ext.group(1), specs):
                continue
            if m.group(1) not in defined and m.group(1) not in parents:
                report.append(f"dangling {m.group(1)}: line {n}")
        for m in CODE.finditer(line):
            file, lineno = m.group(1), m.group(2)
            if "/" not in file and not file.startswith("."):
                continue
            if lineno:
                report.append(f"line-cite {file}{lineno}: line {n}")
            if not os.path.exists(file) and "no spec yet" not in line:
                report.append(f"missing-path {file}: line {n}")

    for n, id_, why in ears(text):
        report.append(f"ears-pattern {id_}: line {n}, {why}")

    old_prose = {x.strip() for x in old_lines}
    for n, line in orphans(text):
        if line not in old_prose:
            report.append(f"orphan-rule: line {n}: {line[:50]}...")

    if upper:
        repo_path = repo_path or path
        added = [i for i in defined if i not in before]
        for ref in upper:
            theirs = rows(git_show(ref, repo_path))
            for id_ in added:
                if id_ in theirs and theirs[id_][0][1] != defined[id_][0][1]:
                    report.append(f"upstack {id_}: {ref} line {theirs[id_][0][0]} holds another row")

    for line in dict.fromkeys(report):
        print(line)
    sys.exit(1 if report else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
