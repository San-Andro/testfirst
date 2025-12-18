import os
import json
import pytest
from heroes import add_and_sort_heroes

@pytest.fixture

def sample_data(tmp_path):
    file_path = tmp_path / "heroes.json"
    data = {
        "squadName": "Super hero squad",
        "homeTown": "Metro City",
        "formed": 2016,
        "secretBase": "Super tower",
        "active": True,
        "members": [{
            "name": "Molecule Man",
            "age": 29,
            "secretIdentity": "Dan Jukes",
            "powers": ["Radiation resistance", "Turning tiny", "Radiation blast"]
        },
        {
            "name": "Madame Uppercut",
            "age": 39,
            "secretIdentity": "Jane Wilson",
            "powers": [
                "Million tonne punch",
                "Damage resistance",
                "Superhuman reflexes"
            ]
        },
        {
            "name": "Eternal Flame",
            "age": 1000000,
            "secretIdentity": "Unknown",
            "powers": [
                "Immortality",
                "Heat Immunity",
                "Inferno",
                "Teleportation",
                "Interdimensional travel"
            ]
        }]
    }
    with open(file_path, "w", encoding = "utf-8") as f:
        json.dump(data, f)

    return file_path

def test_add_and_sort(sample_data, tmp_path):
    new_file = tmp_path / "heroes_new.json"
    new_heroes = [
        {
            "name": "name1",
            "age": 444,
            "secretIdentity": "secretIdentity1",
            "powers": [
                "power111",
                "power222",
                "power333"
            ]
        },
        {
            "name": "name2",
            "age": 555,
            "secretIdentity": "secretIdentity2",
            "powers": [
                "power444",
                "power555",
                "power666"
            ]
        },
    ]

    result = add_and_sort_heroes(sample_data, new_file, new_heroes)

    assert len(result) == 5

    ages = [hero["age"] for hero in result]
    assert ages == sorted(ages)

    assert os.path.exists(new_file)