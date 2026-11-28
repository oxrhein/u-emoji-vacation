#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry program.

The single emoji for the dream vacation is the moai statue: 🗿

Why this one, against the judge's brief (most important first):

1. It lands on a dream vacation. A moai is Easter Island in one
   glance — a faraway Pacific island you fly hours to reach, stone
   giants watching the ocean. It is not a generic holiday symbol; it
   points at one particular dream, a place, not a mood.
2. It is a postcard at a glance. A giant stone head against the sky:
   a stranger sees the place before reading a word, because there
   are no words to read.
3. It is personal and specific rather than generic. Thousands of
   entries will send a beach 🏖️, a plane ✈️, a palm tree 🌴, an
   island 🏝️ or a flamingo 🦩. A moai is a deliberate choice — the
   one emoji that only means one island on Earth.
4. It carries a spark of wit. A thousand-year-old statue as a holiday
   plan is slightly absurd and joyful: the dream is not to relax, it
   is to stand next to a giant head in the middle of nowhere. The
   surprise is the point.
5. It reads instantly across cultures and screens. Everyone knows a
   moai at small size; it needs no explaining and no caption.

The program writes exactly that one emoji to entry.txt in the
output folder and nothing else: no newline, no words, no caption.
The gate wants UTF-8 text of 1 to 8 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# 🗿 MOAI (U+1F5FF): one code point, four UTF-8 bytes.
# Easter Island in one glance — specific, vivid, and a fresh pick
# instead of the beach/plane/palm/flamingo defaults everyone sends.
ENTRY_EMOJI = "🗿"


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_emoji(emoji: str) -> None:
    """Exactly one emoji: one code point, 1-8 characters, not blank."""
    assert len(emoji) == 1, "entry must be exactly one emoji"
    assert emoji.strip() != "", "entry must not be only whitespace"
    assert 1 <= len(emoji) <= 8, "entry must be 1-8 characters"
    # A single emoji is a single code point outside the ASCII range.
    assert ord(emoji) > 127, "entry must be an emoji, not plain text"
    # And it must sit in a real emoji block, not a stray symbol: the
    # moai lives in the Miscellaneous Symbols and Pictographs block
    # (U+1F300–U+1F5FF).
    assert 0x1F300 <= ord(emoji) <= 0x1F5FF, "entry must be a pictograph emoji"


def main() -> None:
    check_emoji(ENTRY_EMOJI)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_EMOJI, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the emoji.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_EMOJI
    assert 1 <= len(written) <= 8
    # Byte-exact: the file must hold the emoji and nothing else — no
    # trailing newline, no BOM, no padding. The moai is four UTF-8
    # bytes (F0 9F 97 BF); anything else on disk is a failure.
    raw = target.read_bytes()
    assert raw == ENTRY_EMOJI.encode("utf-8"), "entry.txt is not byte-exact"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must have no BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    assert target.stat().st_size == len(raw) == 4
    print("wrote entry.txt:", ENTRY_EMOJI, "(4 bytes, no newline)")


if __name__ == "__main__":
    main()
