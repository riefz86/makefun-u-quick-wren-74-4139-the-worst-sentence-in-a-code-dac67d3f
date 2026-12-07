import os

# One line, no setup: the worst sentence a developer can hear in a code
# review — the reviewer hijacked the PR instead of reviewing it.
ENTRY = "I rewrote your entire PR during the review, so approve mine and we'll pretend the diff was always this clean."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
