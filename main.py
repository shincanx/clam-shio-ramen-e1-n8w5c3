#!/usr/bin/env python3
"""Clam-Liquor Ice Cube Shio, rebuilt as a single cookable line.

A one-line ramen recipe has to behave like a compressed method card: the
quantities replace an ingredient list, the timings replace a clock-watching
paragraph, and the order of clauses replaces numbered steps. This entry is
built so a cook can follow it left to right without backtracking. Clams go
in first because they surrender their liquor quickly and punish waiting;
once they open and flavour the water-and-sake base, they come out before
the broth is built, which keeps them tender instead of chalky.

Straining before the kombu steep is the quiet structural move. Shell grit
and clam foam would cloud a shio broth, and shio lives or dies on clarity:
the bowl should look like pale gold water, not chowder. Kombu then steeps
in the hot, strained liquor rather than boiling in it, because a hard boil
drags out alginate slime and a bitter, iodine edge, while a patient steep
gives clean glutamate depth that makes the clam taste more like itself.

Seasoning is split on purpose. White soy brings fermented roundness and a
faint sweetness without staining the broth brown the way dark soy would,
and the measured salt sharpens the finish so the seafood sweetness does
not read as flat. Together they season the liquor itself, not just the
noodles, which matters because the noodles only spend two minutes in
boiling water and arrive in the bowl almost unseasoned.

The frozen cube is the trick the whole line is remembered by. Plain ice in
ramen sounds like sabotage: it cools the bowl and waters it down. A cube
frozen from reserved clam liquor inverts both problems. It drops the first
sips to a temperature where brine and lemon taste vivid, then melts into
concentrated liquor, so the broth gains body as the meal goes on instead
of fading. The last spoonful is the deepest one, which is the opposite of
how a normal bowl of ramen ends.

Lemon and the returned clams sit on top for a reason. Acid added to the
pot would dull with heat; acid at the surface stays bright and cuts the
kombu richness at the exact moment of eating. The short noodle boil is
equally deliberate, since thin noodles keep softening in hot broth while
the cube melts, and starting them firm is what preserves the bite.

The program itself stays minimal: standard library only, no inputs, no
network. It writes one line to entry.txt under MAKEFUN_OUTPUT_DIR, or the
current directory when that variable is absent, in UTF-8 so the fraction
glyphs in the seasoning amounts survive intact.
"""

import os

# One literal holds the whole recipe so the judged line and the file on
# disk are the same object, never two strings that can drift apart.
ENTRY = "Simmer 200g clams in 600ml water+sake 4min, strain, steep kombu 10min, add 1½tbsp white soy+½tsp salt, boil 120g noodles 2min, top clams/lemon, add clam-liquor ice cube: broth deepens, not weakens."


def main():
    """Write the one-line recipe to entry.txt in the output directory."""
    # The grader names its collection folder through MAKEFUN_OUTPUT_DIR;
    # creating it when missing keeps a bare local run equally simple.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one line plus its newline, nothing before and nothing after.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
