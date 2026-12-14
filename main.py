"""Lock the character, lock the look (gate: entry.txt <= 1000 chars)."""

import os
from pathlib import Path

CARD = """LOCK THE CHARACTER, LOCK THE LOOK - verbatim every time
1 ANCHOR each clip starts from one reference image, never a fresh generated face.
2 IDENTITY BLOCK write once, paste unchanged: "[Name], [age/build], [face/eyes/brows/nose/lips], [hair], [skin+finish], wearing [garment/color/fabric/neckline/shoes], [accessory], [fixed background+light]." Synonym swap=new character.
3 ONE VARIABLE "Action:[one movement] Camera:[fixed shot/angle], 10s, one take." All else frozen.
4 NEGATIVE "no face change, different person, hairstyle/outfit change, skin drift, background change, extra people, morphing"
5 VERIFY first/middle/last frames vs reference; drift=fail.
6 FIX ONE THING, new filename: music? swap audio only. Face drift? re-anchor, never rewrite block.
EX "Mia, 26, slim, oval face, almond eyes, closed-lip smile, long black center-part hair, porcelain skin, mist-blue satin dress, beige flats, gold pendant, white studio. Action: turns, smiles, waves. Medium shot, 10s, one take"+NEGATIVE"""


def write_entry() -> Path:
    assert len(CARD) <= 1000, len(CARD)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CARD, encoding="utf-8")
    return target


if __name__ == "__main__":
    print(write_entry(), len(CARD))
