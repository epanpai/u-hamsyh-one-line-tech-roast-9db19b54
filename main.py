#!/usr/bin/env python3
"""One-Line Tech Roast — entry.

Writes exactly one roast line to /output/entry.txt (1-160 UTF-8
characters, not only whitespace), as the sealed scorer's gate
requires. Deterministic, stdlib only, no network, no secrets,
no randomness.
"""

import os

ENTRY = "My AI assistant apologized for the mistake, then confidently made it again in a nicer font."

# Why this line: five candidates were drafted and program-counted (see
# BUILD_LOG.md). This one won because it roasts the AI model itself on
# its most recognisable tic — the cheerful apology followed by the same
# mistake, repeated with total confidence — and the kicker ("in a nicer
# font") snaps the setup somewhere the reader did not see coming. It is
# specific to chatbots (not a recycled printer/robot/cloud joke), lands
# on the first read, and every word earns its place in 91 characters.


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 160 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    # The gate counts characters but the file must be valid UTF-8: prove
    # the entry round-trips through UTF-8 before anything is written.
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry not UTF-8 clean"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
