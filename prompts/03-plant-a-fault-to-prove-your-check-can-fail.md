# Plant a fault to prove your check can fail

Kind: Task prompt

## Prompt

> We just added [describe the check — e.g. "a hash verification step or form validator"]. Now prove the check actually works: introduce one deliberate wrong value (flip a boolean, change a byte, or invert a condition). Run the check (or give me the command to run) and prove it fails with a clear error. Once confirmed, revert the fault and prove it passes again.

## You will know it worked when

you see a clear failure message from the planted fault, followed by a clean pass after the revert — two distinct outcomes proving the check is real.
