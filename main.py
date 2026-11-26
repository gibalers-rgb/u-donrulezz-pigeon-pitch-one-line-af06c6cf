"""Pigeon Pitch, One Line — make.fun entry.

Writes one line (<=200 chars) to /output/entry.txt: the elevator pitch
a city pigeon gives investors for its startup.

The pitch: a pigeon selling premium ad space on statues. The joke lands
on two twists — clients who "look up to us" (literally, at statues) and
the seed round already eaten — told entirely in the pigeon's own voice,
with city life (statues, crumbs, term sheets) doing the work.
"""

import os

PITCH = (
    "My startup sells premium ad space on statues \u2014 zero rent, "
    "and every client looks up to us. The seed round? I already ate it. "
    "Bring crumbs, not term sheets."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the pitch if it meets the gate, else fail loudly."""
    text = text.strip()
    if not text:
        raise SystemExit("pitch is empty")
    if "\n" in text:
        raise SystemExit("pitch must be one line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"pitch is {len(text)} chars, over the {MAX_CHARS} cap")
    return text


def main() -> None:
    text = validate(PITCH)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
