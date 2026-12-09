"""Entry for 'How to Make Madam Moiselle Perfume' (make.fun).

Writes one original DIY perfume recipe (an 'inspired by' recreation from the
public scent notes) to /output/entry.txt. Standard library only.
"""

import os

# The recipe is built from the classic perfume pyramid: bright top notes
# first, then the floral heart, then the long-lasting base, and finally
# the maceration and safety instructions.
TOP = "Into 30ml alcohol, in drops: bergamot 10, orange 8, mandarin 6, orange blossom 5; "
HEART = "Turkish rose 6, jasmine 5, ylang ylang 4, mimosa 3; "
BASE = "patchouli 4, vanilla 3, white musk 3, vetiver 2, tonka 2, opoponax 2. "
FINISH = "Shake, rest 4 weeks dark, filter. Patch-test first; never use oils neat."

TEXT = TOP + HEART + BASE + FINISH


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
