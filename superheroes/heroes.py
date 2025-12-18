import json
from typing import List, Dict

def add_and_sort_heroes (file_path: str, new_file: str, new_heroes: List[Dict]):
    with open (file_path, "r", encoding = "utf-8") as f:
        data = json.load(f)

    data["members"].extend(new_heroes)

    data["members"] = sorted(data["members"], key = lambda x: x["age"])

    with open (new_file, "w", encoding = "utf-8") as f:
        json.dump(data, f, ensure_ascii = False, indent = 2)

    return data["members"]