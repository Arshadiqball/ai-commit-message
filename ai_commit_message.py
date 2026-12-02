"""Draft a commit message from added lines."""
from __future__ import annotations

def message(diff: str) -> dict:
    current = ""
    counts: dict[str, int] = {}
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
        elif line.startswith("+") and not line.startswith("+++") and current:
            counts[current] = counts.get(current, 0) + 1
    if not counts:
        raise ValueError("diff has no added lines")
    files = ", ".join(sorted(counts))
    subject = f"Update {files}"
    if len(subject) > 72:
        subject = f"Update {len(counts)} files"
    body = "\n".join(f"- {name}: {count} added line(s)" for name, count in sorted(counts.items()))
    return {"subject": subject, "body": body}

def main() -> None:
    print(message("+++ b/app.py\n+value = 1\n")["subject"])

if __name__ == "__main__":
    main()
