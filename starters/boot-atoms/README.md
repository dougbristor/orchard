# Boot atoms

A boot atom is one thing to do, and when to do it. At the start of a session, load the atoms marked `always` plus those
whose trigger words match the task. This replaces one long rules file that is read in full and then forgotten.

## Format

One markdown file per atom, in [atoms/](atoms/):

```
---
when: always            # or trigger words, such as: publish release upload
why: [file or note that explains it]
since: YYYY-MM-DD
---
The thing to do, in 400 characters or fewer.
```

- `when`, `why` and `since` are required.
- The body is only what to do. The reason stays in the file named by `why`, read when the line alone is not enough.
- Retire an atom nothing has used for a while. Move it aside instead of deleting it.

Four general atoms to start from are in [atoms/](atoms/). Check yours with `python3 checks/check.py --atoms <your atoms folder>`.
