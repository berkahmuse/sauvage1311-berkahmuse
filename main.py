#!/usr/bin/env python3
"""Write the gram-weighed Sauvage-inspired DIY recipe entry."""
import os
from pathlib import Path

ENTRY = (
    "Original inspired-by formula (not the commercial one), weighed for 30 ml.\n"
    "Concentrate: Calabrian bergamot oil 1.20 g; lavender oil 0.70 g; "
    "Sichuan pepper oil 0.25 g; star anise oil 0.08 g; ambroxan 0.90 g; "
    "vanilla absolute 0.35 g.\n"
    "Warm 5 g perfumer's alcohol in a glass beaker, dissolve the ambroxan "
    "and vanilla, add lavender, pepper and star anise, and stir in the "
    "bergamot last. Seal and macerate 10 days in the dark, swirling daily: "
    "citrus first, peppered lavender heart, dry ambroxan-vanilla base.\n"
    "Add perfumer's alcohol to 30 ml total (about 26.5 ml; near 12% "
    "concentrate), rest 21 days, then filter into a spray bottle. "
    "Weighing keeps every remake identical.\n"
    "Safety: patch-test before wearing; keep flammable alcohol from heat "
    "and flame, mix with ventilation, avoid eyes, use FCF bergamot in sun, "
    "and store sealed, cool and dark.\n"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
