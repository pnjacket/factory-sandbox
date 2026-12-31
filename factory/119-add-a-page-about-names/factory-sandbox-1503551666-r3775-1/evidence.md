# Evidence
Change: one sentence added to docs/names.md ("An empty name is used as it is, too.").
Command: python3 -c "from greet import greet; print(repr(greet('')))"
Output: 'Hi there, !!'
The empty name is used unchanged, as the new sentence says. Only docs were changed; no tests run.
