
import csv
import random
from pathlib import Path

Project_dir = Path(__file__).resolve().parent.parent
Input_file = Project_dir / "data" / "processed data" / "human_moves_1000_1099.csv"
Train_file = Project_dir / "data" / "processed data" / "train.csv"
Test_file = Project_dir / "data" / "processed data" / "test.csv"

Game_ids = set()

with open(Input_file, "r", encoding="utf-8") as File:
    Reader = csv.DictReader(File)
    for Row in Reader:
        Game_ids.add(Row["game_id"])

Game_ids = list(Game_ids)

random.seed(42)
random.shuffle(Game_ids)

Split_index = int(len(Game_ids) * 0.8)

Train_games = set(Game_ids[:Split_index])
Test_games = set(Game_ids[Split_index:])

print("Training games:", len(Train_games))
print("Testing games:", len(Test_games))

with open(Input_file, "r", encoding="utf-8") as Input:
    Reader = csv.DictReader(Input)
    Columns = Reader.fieldnames
    with open(Train_file, "w", newline="", encoding="utf-8") as Train:
        with open(Test_file, "w", newline="", encoding="utf-8") as Test:
            Train_writer = csv.DictWriter(Train, fieldnames=Columns)
            Test_writer = csv.DictWriter(Test, fieldnames=Columns)
            Train_writer.writeheader()
            Test_writer.writeheader()

            for Row in Reader:
                if Row["game_id"] in Train_games:
                    Train_writer.writerow(Row)
                else:
                    Test_writer.writerow(Row)

print("\nDataset splitting completed!")
print("Training file:", Train_file)
print("Testing file:", Test_file)
