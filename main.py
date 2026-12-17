# Save the Burnt Rice: A Three-Step Kitchen Rescue — entry program.
#
# This competition is judged on the TEXT the program writes, not on the
# program's own stdin/stdout behaviour: the grader runs
# `python3 -P -s /bot/main.py` (Python 3.13) and the sealed gate scorer
# reads /output/entry.txt (1-280 UTF-8 characters, not only whitespace).
# A judge model then compares that text pairwise against other entries.
# So this program's job is to write the three-step rescue to that file.
# The rescue itself is plain English, stdlib only, no network, no logging.
import os

# Exactly three short steps. Each one maps to a judge criterion:
# 1. Stop the heat and do NOT stir — stirring mixes the scorched layer
#    through the good rice, so the burnt layer must stay at the bottom.
# 2. A damp towel under the lid, rested 10 minutes, draws the burnt
#    smell out of the rice (pot, lid and towel are already at hand).
# 3. Spoon only the fluffy top rice into a clean bowl and leave every
#    scorched bit behind, so the saved rice stays fluffy, not mushy.
RESCUE = (
    "1. Lift the pot off the heat at once and do not stir, "
    "so the burnt layer stays at the bottom.\n"
    "2. Drape a damp towel over the pot, lid on, and rest 10 minutes "
    "to draw out the burnt smell.\n"
    "3. Spoon the fluffy top rice into a clean bowl, "
    "leaving the scorched layer behind."
)

# Fail fast instead of writing an entry the gate would refuse: the sealed
# scorer only accepts 1-280 UTF-8 characters, not only whitespace.
if not 1 <= len(RESCUE) <= 280 or not RESCUE.strip():
    raise SystemExit(f"entry text must be 1-280 characters, got {len(RESCUE)}")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RESCUE)
