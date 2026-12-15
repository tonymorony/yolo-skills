#!/usr/bin/env python3
"""Check a hub ticket and its stories against the spec they build.

Usage: python3 -I ticket_lint.py <spec.md> <hub.md> <story.md> ...

Run it from the repository root. Each ticket is one Markdown file: the
description as the tracker shows it, or the draft. The file name (WEB-448.md,
story-2.md) names the ticket in the report. The **scope** of the hub is
every ID of this spec in its Spec section ("BR-35 to BR-41, EC-55"): the
rules that its stories build. A row of the Stories table that holds no ticket
ID (a "Later" row) may list IDs too; they count as built later. It reports:

- no-scope: the hub has no Spec section that cites this spec.
- uncovered: a rule in the scope that no story criterion cites. Only the
  Acceptance Criteria and Technical Considerations count, the hub's own
  Technical Considerations included. A range "BR-18.2 to BR-18.10" names
  each row between; a bare BR-26 names all its sub-rows.
- parent-cite: a criterion cites a bare rule ID that has sub-rules (BR-26
  for BR-26.1 to BR-26.5). A whole-rule cite hides a sub-rule that no
  sentence states; cite the sub-rules the criterion states.
- outside-scope: a criterion cites a rule (BR, not an EC example) that
  the hub's Spec section leaves out. Add it to the scope, or move it to
  the story that owns it.
- listed-not-used: a story lists an ID under Business Rules, and its
  criteria cite none of its rows. The list then claims a rule that no
  sentence builds.
- stale-cite: a ticket cites an ID of this spec that has no row, or whose
  row is Retired.
- cross-ticket-ac: a ticket points to a criterion of another ticket
  ("AC 4 of WEB-290"). Each story holds the full text of its criteria.
- rich-mention: a ticket names another ticket by a bare ID, a rich mention
  (`<issue ...>`) or a bare URL. Linear shows each as a card with the whole
  title. Write `[WEB-312](<url>)`: the ID only.
- no-release: the hub has no Release section, or its Release section names
  no ticket and does not say "each story releases alone". The section names
  the story that switches the slice on, and what keeps it off in production
  until then.

A cite of another spec ("intelligence-home BR-4", "BR-4 in the Firm
Management spec") is not checked. Nothing printed means no finding.
"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("spec_lint", os.path.join(HERE, "spec_lint.py"))
spec_lint = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(spec_lint)

ONE = r"((?:BR|EC|OQ)-\d+(?:\.\d+)?)"
RANGE = re.compile(ONE + r"\s+to\s+" + ONE)
H2 = re.compile(r"^#{1,3}\s+(.+?)\s*$")
CROSS_AC = re.compile(r"\bACs?\s*\d+(?:\s*(?:to|and|,)\s*\d+)*\s+(?:of|in)\s+\[?[A-Z]+-\d+", re.I)
MENTION = re.compile(r"<(?:issue|pull-request)\b|(?<![(<])https://linear\.app/[\w-]+/issue/[A-Z]+-\d+(?![^\s)]*>?\))")
LINKED = re.compile(r"\[[^\]]*\]\([^)]*\)|<[^>\s]*>|https?://\S+|`[^`]*`")
BARE_TICKET = re.compile(r"(?<![\w/\[-])(?!(?:BR|EC|OQ|AC|UC|ER|EG)-)[A-Z]{2,5}-\d+\b")
TICKET = re.compile(r"\b[A-Z]{2,5}-\d+\b")
RELEASES_ALONE = re.compile(r"each story releases alone", re.I)
CRITERIA = ("acceptance criteria", "technical considerations")


def key(id_):
    """A sort key: kind, major, minor (-1 for a bare ID)."""
    kind, num = id_.split("-")
    major, _, minor = num.partition(".")
    return kind, int(major), int(minor) if minor else -1


def table(spec_text):
    """Each row ID of the spec, with whether its row is Retired."""
    rows = {}
    for line in spec_text.splitlines():
        m = spec_lint.ROW.match(line)
        if m and m.group(1).split("-")[0] in ("BR", "EC", "OQ"):
            rows[m.group(1)] = spec_lint.retired(spec_lint.cells_of(line))
    return rows


def leaves(id_, rows):
    """The live rows an ID names: its sub-rows when it has any, else itself."""
    kids = [r for r in rows if r.startswith(id_ + ".") and not rows[r]]
    if kids:
        return set(kids)
    return {id_} if id_ in rows and not rows[id_] else set()


def expand(start, end, rows):
    """The rows from start to end; an end with no minor takes all its minors."""
    k0, k1 = key(start), key(end)
    if k0[0] != k1[0]:
        return {start, end}
    lo = k0[1:]
    hi = (k1[1], k1[2] if k1[2] >= 0 else 10 ** 6)
    ends = {e for e in (start, end) if not any(r.startswith(e + ".") for r in rows)}
    inside = {r for r in rows if key(r)[0] == k0[0] and lo <= key(r)[1:] <= hi and not rows[r]}
    return inside | ends


def foreign_cites(text, names, slug):
    """For each line, the spec of each ID cite in order; None for this spec."""
    out = {}
    for n, s, i in spec_lint.cites(text, names, slug):
        out.setdefault(n, []).append((i, s if s and s != slug else None))
    return out


def ids_in(text, rows, foreign, exact=False):
    """The IDs of this spec that the text cites, ranges expanded.

    exact=False also returns each bare ID as written; exact=True returns the
    leaf rows only, where a bare ID with sub-rows names none of them.
    """
    found = set()
    for n, line in enumerate(text.splitlines(), 1):
        order = list(foreign.get(n, []))
        mine = {}
        for m in spec_lint.ID.finditer(line):
            spec = next((s for k, (i, s) in enumerate(order) if i == m.group(1)), None)
            hit = next((k for k, (i, s) in enumerate(order) if i == m.group(1)), None)
            if hit is not None:
                order.pop(hit)
            mine[m.start()] = spec is None
        for m in RANGE.finditer(line):
            if mine.get(m.start(1)) and mine.get(m.start(2)):
                found |= expand(m.group(1), m.group(2), rows)
        found |= {m.group(1) for m in spec_lint.ID.finditer(line) if mine.get(m.start())}
    if exact:
        return {i for i in found if i in rows and not rows[i] and not any(
            r.startswith(i + ".") for r in rows)}
    return found


def sections(text):
    """Map each heading (lower case) to its text."""
    out, name = {"": []}, ""
    for line in text.splitlines():
        m = H2.match(line)
        if m:
            name = m.group(1).strip("*: ").lower()
            out.setdefault(name, [])
        else:
            out[name].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def cited_ids(text, rows, names, slug, exact=False):
    return ids_in(text, rows, foreign_cites(text, names, slug), exact)


def main(argv):
    if len(argv) < 3:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    spec_path, hub_path, story_paths = argv[0], argv[1], argv[2:]
    spec_text = open(spec_path, encoding="utf-8").read()
    slug = os.path.basename(spec_path)[:-3]
    names = spec_lint.spec_names(os.path.dirname(spec_path) or ".")
    names.setdefault(slug, slug)
    rows = table(spec_text)
    label = lambda p: os.path.splitext(os.path.basename(p))[0]
    report, covered = [], set()

    stories = {}
    for path in [hub_path] + story_paths:
        text = open(path, encoding="utf-8").read()
        for i in sorted(cited_ids(text, rows, names, slug), key=key):
            if i not in rows and not any(r.startswith(i + ".") for r in rows):
                report.append(f"stale-cite {label(path)} {i}: no such row")
            elif rows.get(i) or (i not in rows and not leaves(i, rows)):
                report.append(f"stale-cite {label(path)} {i}: row is Retired")
        for n, line in enumerate(text.splitlines(), 1):
            if CROSS_AC.search(line):
                report.append(f"cross-ticket-ac {label(path)} line {n}: {CROSS_AC.search(line).group(0)}")
            bare = BARE_TICKET.findall(LINKED.sub(" ", line))
            if MENTION.search(line) or bare:
                report.append(f"rich-mention {label(path)} line {n}: write [ID](<url>)")
        parts = sections(text)
        if path == hub_path:
            # Shared Technical Considerations of the hub build rules for every story.
            hub_tc = "\n".join(v for k, v in parts.items() if k.startswith("technical considerations"))
            covered |= set().union(*[leaves(i, rows) for i in cited_ids(hub_tc, rows, names, slug)] or [set()])
            continue
        built_text = "\n".join(v for k, v in parts.items() if k.startswith(CRITERIA))
        named = cited_ids(built_text, rows, names, slug)
        built = set().union(*[leaves(i, rows) for i in named] or [set()])
        for i in sorted(named, key=key):
            kids = sorted((r for r in rows if r.startswith(i + ".") and not rows[r]), key=key)
            if i not in rows and kids:
                report.append(f"parent-cite {label(path)} {i}: a criterion cites the whole rule; "
                              f"cite the sub-rules it states ({kids[0]} to {kids[-1]})")
        stories[label(path)] = built
        covered |= built
        for i in sorted(cited_ids(parts.get("business rules", ""), rows, names, slug), key=key):
            if leaves(i, rows) and not leaves(i, rows) & built:
                report.append(f"listed-not-used {label(path)} {i}: under Business Rules, cited by no criterion")

    hub = open(hub_path, encoding="utf-8").read()
    spec_part = next((v for k, v in sections(hub).items() if k == "spec"), "")
    scope = set().union(*[leaves(i, rows) for i in cited_ids(spec_part, rows, names, slug)] or [set()])
    later_text = "\n".join(l for l in hub.splitlines()
                           if l.lstrip().startswith("|") and not TICKET.search(l.split("|")[1]))
    later = set().union(*[leaves(i, rows) for i in cited_ids(later_text, rows, names, slug)] or [set()])
    if not scope:
        report.append(f"no-scope {label(hub_path)}: name the rules of this spec in a Spec section")
    else:
        for i in sorted(scope - covered - later, key=key):
            report.append(f"uncovered {i}: in the scope of {label(hub_path)}, stated by no story criterion")
        for story, built in stories.items():
            for i in sorted(i for i in built - scope if i.startswith("BR-")):
                report.append(f"outside-scope {story} {i}: cited by a criterion, missing from the Spec "
                              f"section of {label(hub_path)}")
    release = next((v for k, v in sections(hub).items() if k.startswith("release")), None)
    if release is None or not (TICKET.search(release) or RELEASES_ALONE.search(release)):
        report.append(f"no-release {label(hub_path)}: name the story that switches the slice on, "
                      "and what keeps it off until then")

    if report:
        print("\n".join(report))
    return 1 if report else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
