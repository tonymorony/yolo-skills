#!/usr/bin/env python3
"""Count the review comments on a pull request, batch by batch.

Usage: python3 -I review_batches.py <pull request number>

Run it in the repository of the pull request. It needs the `gh` CLI.
A batch is one submitted review of a person who is not the author. The
count is the new threads of that review; replies are left out.

It prints one line for each batch: date, reviewer, new threads. The last
line reads "falling" when each reviewer's latest batch is at most half
of that reviewer's batch before it, and "not falling" otherwise. A review
that does not fall will not end by itself: see REVIEW-REPLIES.md, "Keep
the round finite".
"""
import json
import subprocess
import sys


def gh(*args):
    out = subprocess.run(["gh", *args], capture_output=True, text=True)
    if out.returncode:
        sys.exit(out.stderr.strip())
    return out.stdout


def main(argv):
    if len(argv) != 1 or not argv[0].isdigit():
        sys.exit(__doc__)
    author = json.loads(gh("pr", "view", argv[0], "--json", "author"))["author"]["login"]
    pages = json.loads(gh("api", "--paginate", "--slurp",
                          f"repos/{{owner}}/{{repo}}/pulls/{argv[0]}/comments"))
    batches = {}
    for c in (c for page in pages for c in page):
        who = c["user"]["login"]
        if who == author or c.get("in_reply_to_id"):
            continue
        batch = batches.setdefault(c["pull_request_review_id"],
                                   {"at": c["created_at"], "who": who, "n": 0})
        batch["at"] = min(batch["at"], c["created_at"])
        batch["n"] += 1
    ordered = sorted(batches.values(), key=lambda b: b["at"])
    by_reviewer = {}
    for b in ordered:
        print(f"{b['at'][:16].replace('T', ' ')}  {b['who']:<24} {b['n']:>3}")
        by_reviewer.setdefault(b["who"], []).append(b["n"])
    print(f"total: {sum(b['n'] for b in ordered)} threads in {len(ordered)} batches")
    rising = [who for who, counts in by_reviewer.items()
              if len(counts) > 1 and counts[-1] * 2 > counts[-2]]
    print("not falling: " + ", ".join(rising) if rising else "falling")


if __name__ == "__main__":
    main(sys.argv[1:])
