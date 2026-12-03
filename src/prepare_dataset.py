import bz2
import csv
from pathlib import Path

Project_dir = Path(__file__).resolve().parent.parent
Input_file = Project_dir / "data" / "raw data" / "maia-chess-testing-set.csv.bz2"
Output_file = Project_dir / "data" / "processed data" / "human_moves_1000_1099.csv"

Selected_columns = [
    "game_id",
    "move_ply",
    "move",
    "board",
    "active_elo",
    "opponent_elo",
    "time_control"
]

# Store IDs of games in chosen rating group
Selected_games = set()

print("Step 1: Finding games in the 1000-1099 rating group...")

with bz2.open(Input_file, "rt", encoding="utf-8") as File:
    Reader = csv.DictReader(File)
    for Row in Reader:
        White_elo = int(Row["white_elo"])
        Black_elo = int(Row["black_elo"])

        if 1000 <= White_elo < 1100 and 1000 <= Black_elo < 1100:
            Selected_games.add(Row["game_id"])

print("Games selected:", len(Selected_games))

Output_file.parent.mkdir(parents=True, exist_ok=True)

print("\nStep 2: Extracting moves from selected games...")

Total_moves = 0

with bz2.open(Input_file, "rt", encoding="utf-8") as Input:
    Reader = csv.DictReader(Input)
    with open(Output_file, "w", newline="", encoding="utf-8") as Output:
        Writer = csv.DictWriter(Output, fieldnames=Selected_columns)
        Writer.writeheader()
        for Row in Reader:
            if Row["game_id"] in Selected_games:
                Selected_row = {Column: Row[Column] for Column in Selected_columns}
                Writer.writerow(Selected_row)
                Total_moves += 1

print("\nDataset preparation completed!")
print("Games selected:", len(Selected_games))
print("Total moves extracted:", Total_moves)
print("Output file:", Output_file)
