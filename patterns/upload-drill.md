# Upload drill

For changing something that is live: a website, a shared folder, a release.

1. Copy what is live now, before touching it.
2. Upload.
3. Read every uploaded file back and compare it with what you meant to send.
4. Prove the comparison can fail: plant one wrong byte and see it caught.
5. Know how to put the old copy back before you need to.

## Example

```
pre-copy: 4 live files saved with their checksums
upload: 4 files sent
read-back: 4 of 4 checksums equal
planted fault: one byte changed in a local copy, comparison failed as it should
rollback: send the 4 saved files back, then read them back too
```
