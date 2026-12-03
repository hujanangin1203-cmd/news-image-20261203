#!/usr/bin/env python3
"""
Sum up 3 December's world news in one image — make.fun bounty
https://make.fun/bounty/news-image-20261203

Entry program. Stdlib only, no network, deterministic:
copies the bundled image (entry.png, built by generate_image.py
with Pillow from the verified news of 3 Dec 2026 — see SOURCES.md)
to output/entry.png. Running it twice writes identical bytes,
as the bounty requires. This is the approach the bounty brief
itself names: "the simplest program copies an image the
repository holds".
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    targets = [os.path.join(HERE, "output", "entry.png")]
    if os.path.isdir("/output"):
        targets.append("/output/entry.png")
    for path in targets:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        shutil.copyfile(SRC, path)
    print("wrote " + targets[0])


if __name__ == "__main__":
    main()
