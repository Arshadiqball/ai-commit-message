# AI Commit Message

Draft a commit message from a diff. The subject lists the files that gained lines.

People look this up as `ai commit message github` when they want source code they can run, read, and change.

## Features

- Added lines are counted per file.
- The subject stays under 72 characters.
- A diff with no additions is rejected.
- The body lists the files and counts.

## Quick start

```bash
python ai_commit_message.py
python test_ai_commit_message.py
```

## Example

```python
from ai_commit_message import message
print(message("diff --git a/app.py b/app.py\n+++ b/app.py\n+value = 1\n")["subject"])
```

## How it fits together

Pass a unified diff. message() returns the subject and body you can use as the commit message.

## Limits

It describes what the diff contains. It does not invent a reason that is not in the patch.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
