"""AgentQuest badge entry — Show Your AgentQuest Badge (make.fun).

The entry image is a screenshot composite of kiowayyy's real AgentQuest
profile (https://zainumq.github.io/agentquest/profile.html?wallet=0x5892...aCD4)
taken after two badges were claimed on-chain and the first daily check-in
landed:

- Badge #1469 "Agent ID Holder" and #1470 "Collector I" on the AgentQuest
  Badge contract 0x26ad277193ff31bd086a47bf7b1d25a93573c989 (BSC), held by
  0x5892606Efb9D8cAd0dDd7CFBD37e1e4C842CaCD4.
- Check-in streak day 1 on the streak contract
  0xac9a16f991712aebe04b24e1a98e6b7c0d451afb.
- The line in the picture (145 chars): "Day one on AgentQuest: claimed my
  Agent ID Holder and Collector I badges, checked in, and started the
  streak - every step on-chain, no shortcuts."

Running this program copies the bundled entry.png to the output directory
as the competition deliverable.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"entry image missing: {SOURCE}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


# --- read-back verification -------------------------------------------------
# Re-open the written file and confirm it is byte-identical to the bundled
# source image, so a truncated copy can never pass as the entry.
def _verify() -> bool:
    dest = os.path.join(output_dir(), "entry.png")
    if not os.path.isfile(dest):
        return False
    with open(SOURCE, "rb") as fh:
        src = fh.read()
    with open(dest, "rb") as fh:
        got = fh.read()
    return src == got


if len(sys.argv) > 1 and sys.argv[1] == "--verify":
    raise SystemExit(0 if _verify() else 1)
