#!/usr/bin/env python3
"""List lines a merge resolution dropped: lines either parent added since the merge base that
appear nowhere in the result. A side cannot mean to delete a line it never saw, so each `gone`
line is a drop the resolver must restore or justify.

  dropped-lines.py [-C repo] [MERGE_SHA]   # no sha: the merge in progress (HEAD, MERGE_HEAD, working tree)

Lines found in the result with small edits are listed as `edited` (usually both sides changed the
same line). Files the other side deleted are listed as `deleted`, with their added-line count.
Exits 1 when any line is `gone`.
"""
import argparse, difflib, os, subprocess, sys

TRIVIAL = set('{}()[];,') | {''}


def git(repo, *args, ok=False):
    r = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, errors='replace')
    if r.returncode and not ok:
        sys.exit(f'git {" ".join(args)}: {r.stderr.strip()}')
    return r.stdout if r.returncode == 0 else None


def meaningful(line):
    s = line.strip()
    return len(s) >= 6 and not set(s) <= TRIVIAL


def added_lines(repo, base, side, path):
    out = git(repo, 'diff', '-U0', '--no-color', base, side, '--', path)
    return [l[1:] for l in out.splitlines() if l.startswith('+') and not l.startswith('+++') and meaningful(l[1:])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-C', dest='repo', default='.')
    ap.add_argument('merge', nargs='?')
    a = ap.parse_args()
    repo = a.repo
    if a.merge:
        p1, p2 = git(repo, 'rev-parse', f'{a.merge}^1', f'{a.merge}^2').split()
        def result(path):
            return git(repo, 'show', f'{a.merge}:{path}', ok=True)
        result_files = git(repo, 'diff', '--name-only', p1, a.merge).split() + git(repo, 'diff', '--name-only', p2, a.merge).split()
    else:
        p1 = git(repo, 'rev-parse', 'HEAD').strip()
        p2 = git(repo, 'rev-parse', 'MERGE_HEAD').strip()
        top = git(repo, 'rev-parse', '--show-toplevel').strip()
        def result(path):
            f = os.path.join(top, path)
            return open(f, errors='replace').read() if os.path.isfile(f) else None
        result_files = git(repo, 'diff', '--name-only', p1).split() + git(repo, 'diff', '--name-only', p2).split() + git(repo, 'ls-files', '--others', '--exclude-standard').split()
    base = git(repo, 'merge-base', p1, p2).strip()

    texts = {}
    def text(path):
        if path not in texts:
            texts[path] = result(path)
        return texts[path]
    # Every line of every file the merge changed: a line moved to another file still counts as kept.
    pool = {l.strip() for f in set(result_files) for l in (text(f) or '').splitlines()}

    gone_total = 0
    for side, other in ((p1, p2), (p2, p1)):
        names = {}
        for row in git(repo, 'diff', '--name-status', '--no-renames', base, side).splitlines():
            st, path = row.split('\t', 1)
            if st != 'D':
                names[path] = st
        for path in sorted(names):
            lines = added_lines(repo, base, side, path)
            if not lines:
                continue
            body = text(path)
            if body is None:
                other_deleted = git(repo, 'cat-file', '-e', f'{other}:{path}', ok=True) is None
                if other_deleted:
                    print(f'deleted  {side[:8]} {path}: {len(lines)} added lines; the other side deleted the file')
                    continue
            mine = (body or '').splitlines()
            for line in lines:
                if line.strip() in pool:
                    continue
                close = difflib.get_close_matches(line.strip(), [m.strip() for m in mine], n=1, cutoff=0.8)
                kind = 'edited' if close else 'gone'
                gone_total += kind == 'gone'
                print(f'{kind:<8} {side[:8]} {path}: {line.strip()[:160]}')
    sys.exit(1 if gone_total else 0)


if __name__ == '__main__':
    main()
