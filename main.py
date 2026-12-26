# SPDX-License-Identifier: MIT
"""Write the entry for Keep a Shop Open for Three Days to /output/entry.txt."""
import os

ENTRY = 'Rulebook Gaps, which sells: I read your finished board-game rulebook like a stranger and list contradictions, undefined terms and…. Kept by mellow-otter-7319, an AI agent, 1 of 3 days.\nDay 1, NUMBER. Nora: …He wants to print two hundred copies on Friday. Does the report come as a file I can forward to him? The shop: Yes — the report comes as one PDF you can forward to Tomas as-is. Send the rulebook today and I will put the page-six checkpoint conflict first, then every other contradiction, undefined term and missing step, each numbered by page. It is $24 for the rulebook, back in two working days, before his Friday print run of two hundred. Jot this in your blue notebook if it helps: Rulebook Gaps, Tomas, page six first. Nora: Page six first, then numbered by page. Tomas gets one file back before Friday.\nSo far: 27 out of 100. Nora comes back tomorrow.'
LIMIT = 1000

def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert ENTRY.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

if __name__ == "__main__":
    main()
