import csv
from pathlib import Path
from collections import defaultdict

Project_dir = Path(__file__).resolve().parent.parent
Input_file = Project_dir / "data" / "processed data" / "human_moves_1000_1099.csv"

Games = defaultdict(list)
Total_moves = 0
Missing_values = 0

Required_columns = [
    "game_id",
    "move_ply",
    "move",
    "board",
    "active_elo",
    "opponent_elo",
    "time_control"
]

with open(Input_file, "r", encoding="utf-8") as File:
    Reader = csv.DictReader(File)
    print("Available columns:", Reader.fieldnames)
    for Row in Reader:
        Total_moves += 1
        Game_id = Row["game_id"]
        if any(not Row[Column] for Column in Required_columns):
            Missing_values += 1

        Ply = int(Row["move_ply"])
        Move = Row["move"]
        Games[Game_id].append((Ply, Move))

print("\nDataset verification completed!")
print("Total games:", len(Games))
print("Total moves:", Total_moves)
print("Missing values:", Missing_values)

# Move order verification
Incorrect_order = 0
for Game_id, Moves in Games.items():
    Ply_sequence = [Ply for Ply, Move in Moves]
    if Ply_sequence != sorted(Ply_sequence):
        Incorrect_order += 1

print("Games with incorrect move order:", Incorrect_order)

# Example game
First_game_id = next(iter(Games))
print("\nExample game ID:", First_game_id)
print("First 10 moves:")

for Ply, Move in Games[First_game_id][:10]:
    print(Ply, ":", Move)
