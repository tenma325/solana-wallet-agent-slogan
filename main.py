#!/usr/bin/env python3
"""Entry for make.fun: One-Line Slogan for a Solana Wallet Agent.

The entry is a single slogan of up to 20 words for a Solana
wallet agent, and it is built on the three things a wallet
user actually cares about. First, ownership: your keys, your
coins, the oldest sentence in self-custody. Second, the
agent itself, on watch, because an agent you cannot leave
guarding the vault is just a chatbot with a balance. Third,
the promise that closes it: the wallet never sleeps, so the
Solana it guards can, which is the whole point of hiring a
machine to stand the night shift in the first place,
checking signatures so its human never has to check the time.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Your keys, your coins, your agent on watch — the wallet "
    "that never sleeps so your Solana can."
)

# Word count, audited twice by the agent on watch: seventeen.
# It counted them at 3 a.m., because it does not sleep either.
WORD_COUNT = 17


def render_entry() -> str:
    """Return the slogan exactly as it will be read."""
    return ENTRY_TEXT


def within_twenty_words(text: str) -> bool:
    """Confirm the slogan is one line of at most 20 words."""
    return "\n" not in text and len(text.split()) <= 20


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert within_twenty_words(text), "slogans stay within 20 words"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
