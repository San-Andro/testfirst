from heroes import add_and_sort_heroes

if __name__ == "__main__":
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

    sorted_heroes = add_and_sort_heroes (
        "heroes.json",
        "heroes_new.json",
        new_heroes
    )

    print("Герои отсортированы по возрасту:")
    for heroes in sorted_heroes:
        print(f"{heroes['name']} ({heroes['age']} age)")