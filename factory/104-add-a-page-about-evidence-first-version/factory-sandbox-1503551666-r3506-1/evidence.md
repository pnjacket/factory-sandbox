# Evidence

Change: adds `docs/evidence.md` (documentation only; no code, so no tests were run).

## Commands run

`git diff --stat origin/main...HEAD`
```
 docs/evidence.md | 10 ++++++++++
 1 file changed, 10 insertions(+)
```

`git diff --name-only origin/main...HEAD`
```
docs/evidence.md
```
Only the one file changes (acceptance criterion 2).

`wc -l docs/evidence.md`
```
10 docs/evidence.md
```
The page says in a few lines that the evidence is the commands run to check the change and what they printed (criterion 1).

`grep -rn evidence --include=*.md .` found no other document that refers to the page, so nothing else needed an update.
