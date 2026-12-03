import bz2
import csv
from pathlib import Path

Project_dir = Path(__file__).resolve().parent.parent
Input_file = Project_dir / "data" / "raw data" / "maia-chess-testing-set.csv.bz2"

Games = {}

print("Scanning the dataset...")

with bz2.open(Input_file, "rt", encoding="utf-8") as File:
    Reader = csv.DictReader(File)
    for Row in Reader:
        Game_id = Row["game_id"]
        White_elo = int(Row["white_elo"])
        Black_elo = int(Row["black_elo"])

        if Game_id not in Games:
            Games[Game_id] = (White_elo, Black_elo)

print("\nDataset scan completed!")

Rating_groups = {}
for White_elo, Black_elo in Games.values():
    if 1000 <= White_elo < 1100 and 1000 <= Black_elo < 1100:
        Group = "1000-1099"

    elif 1100 <= White_elo < 1200 and 1100 <= Black_elo < 1200:
        Group = "1100-1199"

    elif 1200 <= White_elo < 1300 and 1200 <= Black_elo < 1300:
        Group = "1200-1299"

    elif 1300 <= White_elo < 1400 and 1300 <= Black_elo < 1400:
        Group = "1300-1399"

    elif 1400 <= White_elo < 1500 and 1400 <= Black_elo < 1500:
        Group = "1400-1499"

    else:
        Group = "Other / Mixed"
    Rating_groups[Group] = Rating_groups.get(Group, 0) + 1

print("\nTotal games:", len(Games))
print("\nGames by rating group:")

for Group, Count in sorted(Rating_groups.items()):
    print(Group, ":", Count)
