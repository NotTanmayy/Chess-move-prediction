import bz2
import csv
from pathlib import Path

Project_dir = Path(__file__).resolve().parent.parent
Input_file = Project_dir / "data" / "raw data" / "maia-chess-testing-set.csv.bz2"

if not Input_file.exists():
    print("Dataset file not found!")
    print("Please check the file location and name.")
else:
    print("Dataset file found!")
    print("\nReading the first five rows...\n")

    with bz2.open(Input_file, "rt", encoding="utf-8") as File:
        Reader = csv.DictReader(File)
        print("Dataset columns:")
        print(Reader.fieldnames)

        print("\nFirst five records:")

        for i, Row in enumerate(Reader):
            if i == 5:
                break

            print("\nRecord", i + 1)
            print("Game ID:", Row["game_id"])
            print("Move number:", Row["move_ply"])
            print("Human move:", Row["move"])
            print("Player rating:", Row["active_elo"])
            print("Board position:", Row["board"])

    print("\nDataset inspection completed!")
