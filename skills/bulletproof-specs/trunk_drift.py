#!/usr/bin/env python3
"""List what the trunk changed under a branch since the branch was cut.

Usage: python3 -I trunk_drift.py [--base REF] [--head REF] [PATH ...]

Run it from the repository root, after a fetch. --base is the trunk
(default origin/develop), --head the branch (default HEAD).

It takes the files that the branch changed since its merge base with the
trunk, adds each PATH (a file or a folder that the ledger names, such as
the views of a page that a rule describes), and prints each trunk commit
since the merge base that touches one of them, with the files it touched.

It prints nothing when the trunk left those files alone. Each line it
prints is a commit to read against the spec: a rule that the branch
states about built behaviour can be false since that commit.
"""
import subprocess
import sys


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True, text=True)
    if out.returncode:
        sys.exit(out.stderr.strip())
    return out.stdout.strip()


def main(argv):
    base, head, paths = "origin/develop", "HEAD", []
    args = iter(argv)
    for a in args:
        if a == "--base":
            base = next(args)
        elif a == "--head":
            head = next(args)
        elif a in ("-h", "--help"):
            sys.exit(__doc__)
        else:
            paths.append(a)
    cut = git("merge-base", base, head)
    mine = git("diff", "--name-only", cut, head).splitlines()
    watched = sorted(set(mine + paths))
    if not watched:
        return
    log = git("log", "--reverse", "--format=%h %cs %s", f"{cut}..{base}", "--", *watched)
    for line in log.splitlines():
        print(line)
        sha = line.split()[0]
        touched = git("show", "--name-only", "--format=", sha, "--", *watched)
        for f in touched.splitlines():
            print(f"    {f}")


if __name__ == "__main__":
    main(sys.argv[1:])
