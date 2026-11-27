# Authorisation queue

When an agent reaches an action that needs a person (publishing, deleting, spending, touching someone else's files), it
adds an item to a queue and carries on with other work. The person reads the queue and approves or declines each item.
An item has to be decidable without opening the conversation it came from.

- Close each item with the outcome, so it is clear what was approved and by whom.
- An approval covers what the item says. If the work changes, ask again.

## Example

```
what: Publish the new help page to the public site
why: It is outward-facing and the old page cannot be restored from the host
size: 3 files, 40 KB
how checked: Read back on the staging copy; a changed byte was caught
```
