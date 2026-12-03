import csv
from pathlib import Path
from collections import defaultdict, Counter

Project_dir = Path(__file__).resolve().parent.parent
Train_file = Project_dir / "data" / "processed data" / "train.csv"
Test_file = Project_dir / "data" / "processed data" / "test.csv"

Train_games = defaultdict(list)
Test_games = defaultdict(list)

with open(Train_file, "r", encoding="utf-8") as File:
    Reader = csv.DictReader(File)
    for Row in Reader:
        Game_id = Row["game_id"]
        Ply = int(Row["move_ply"])
        Move = Row["move"]

        Train_games[Game_id].append((Ply, Move))

with open(Test_file, "r", encoding="utf-8") as File:
    Reader = csv.DictReader(File)
    for Row in Reader:
        Game_id = Row["game_id"]
        Ply = int(Row["move_ply"])
        Move = Row["move"]
        Test_games[Game_id].append((Ply, Move))

Trigram_counts = defaultdict(Counter)

print("Training the Trigram model...")

for Game_id, Moves in Train_games.items():
    Moves.sort(key=lambda x: x[0])
    Move_sequence = [Move for Ply, Move in Moves]
    for i in range(len(Move_sequence) - 2):
        Previous_two_moves = (Move_sequence[i], Move_sequence[i + 1])
        Next_move = Move_sequence[i + 2]
        Trigram_counts[Previous_two_moves][Next_move] += 1

print("Trigram training completed!")

Total_predictions = 0
Unknown_contexts = 0

Top_1_correct = 0
Top_3_correct = 0
Top_5_correct = 0

print("\nEvaluating the test dataset...")

for Game_id, Moves in Test_games.items():
    Moves.sort(key=lambda x: x[0])
    Move_sequence = [Move for Ply, Move in Moves]

    for i in range(len(Move_sequence) - 2):
        Previous_two_moves = (
            Move_sequence[i],
            Move_sequence[i + 1]
        )

        Actual_move = Move_sequence[i + 2]

        Total_predictions += 1

        if Previous_two_moves not in Trigram_counts:
            Unknown_contexts += 1
            continue

        Predictions = Trigram_counts[Previous_two_moves]

        Top_moves = [Move for Move, Count in Predictions.most_common(5)]

        if Actual_move in Top_moves[:1]:
            Top_1_correct += 1

        if Actual_move in Top_moves[:3]:
            Top_3_correct += 1

        if Actual_move in Top_moves[:5]:
            Top_5_correct += 1

if Total_predictions > 0:

    Top_1_accuracy = (Top_1_correct / Total_predictions) * 100
    Top_3_accuracy = (Top_3_correct / Total_predictions) * 100
    Top_5_accuracy = (Top_5_correct / Total_predictions) * 100

    Coverage = ((Total_predictions - Unknown_contexts) / Total_predictions) * 100

    print("\n========== TRIGRAM RESULTS ==========")
    print("Test games:", len(Test_games))
    print("Total predictions:", Total_predictions)
    print("Unknown contexts:", Unknown_contexts)
    print(f"Model coverage: {Coverage:.2f}%")
    print(f"Top-1 accuracy: {Top_1_accuracy:.2f}%")
    print(f"Top-3 accuracy: {Top_3_accuracy:.2f}%")
    print(f"Top-5 accuracy: {Top_5_accuracy:.2f}%")
    print("====================================")

else:
    print("No test predictions were available.")
