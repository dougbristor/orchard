# Memo format

A memo is a short note written at the moment something happens, while the reason is still known. One memo holds one
thing. Keep the three lines.

## Example

```
What: The upload script now reads every file back after sending it.
Why: A file was reported sent but the server still had the old one.
How: Added a checksum comparison after each upload; changed one byte on purpose and saw it fail.
```
