from dancer_constants import LEVELS, ROLES, STYLES
from models import Dancer
import os
from pathlib import Path
import random

RECORDS_DIR_NAME = "records"
RECORDS_DIR = Path(__file__).parent / RECORDS_DIR_NAME
if not os.path.isdir(RECORDS_DIR):
    print(f"Creating new {RECORDS_DIR_NAME} directory")
    os.mkdir(RECORDS_DIR)

def make_dancer(dancer_id, all_ids):
    # Assign any combination of the 4 styles, each having any combination of roles and levels
    danced_styles = random.sample(STYLES, k=random.randint(1, 4))
    styles = {style: {"role": None, "level": None} for style in danced_styles}
    for style in styles:
        styles[style]["role"] = random.choice(ROLES)
        styles[style]["level"] = random.choice(LEVELS)

    # partner preferences: 0-2 wanted, 0-1 excluded (excluding self)
    others = [i for i in all_ids if i != dancer_id]
    wants = random.sample(others, k=min(random.randint(0, 2), len(others)))
    remaining = [i for i in others if i not in wants]
    excludes = random.sample(remaining, k=min(random.randint(0, 1), len(remaining)))
    
    return Dancer(
        id=dancer_id,
        name=f"Dancer_{dancer_id}",
        styles=styles,
        height_in=round(random.uniform(60, 76), 1),  # inches, no shoes
        wants=wants,
        excludes=excludes,
    )

def generate_dancers(n=10, seed=None):
    if seed is not None:
        random.seed(seed)
    ids = list(range(1, n + 1))
    return [make_dancer(i, ids) for i in ids]

def dancer_to_string(dancer):
    dancer_str = ""
    dancer_dict = dancer.model_dump()
    for key in dancer_dict.keys():
        dancer_str += f"{key}: {dancer_dict[key]}\n"
    dancer_str += "\n"
    return dancer_str

def record_dancers(dancers, file_name):
    """Stores a list in a txt file"""
    with open(RECORDS_DIR / f"{file_name}.txt", "w") as f:
        for dancer in dancers:
            f.write(dancer_to_string(dancer))
    