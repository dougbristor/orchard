# Story format

A story is written when a session ends, from its memos. It is for whoever comes later and wants to know how the work
went, not only where it stands (that is the [handover](HANDOVER.md)). Mark each line so it can be scanned:
`+` something done, `!` a problem and its cause, `=` a decision, `?` still open.

## Example

```
+ Upload now reads each file back.
! A file reported as sent was stale: nothing compared the server's copy.
= The person decided uploads wait for their word.
? Old files on the server are not yet removed.
```

For a hard bug, the `!` line says what was seen, what caused it and what fixed it.
