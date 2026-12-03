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

Bigram_counts = defaultdict(Counter)
Trigram_counts = defaultdict(Counter)

print("Training both statistical models...")

for Game_id, Moves in Train_games.items():
    Moves.sort(key=lambda x: x[0])
    Move_sequence = [Move for Ply, Move in Moves]

    for i in range(len(Move_sequence) - 1):
        Previous_move = Move_sequence[i]
        Next_move = Move_sequence[i + 1]
        Bigram_counts[Previous_move][Next_move] += 1

    for i in range(len(Move_sequence) - 2):
        Previous_two_moves = (
            Move_sequence[i],
            Move_sequence[i + 1]
        )
        Next_move = Move_sequence[i + 2]
        Trigram_counts[Previous_two_moves][Next_move] += 1
print("Both models trained!")

Total_predictions = 0

Bigram_unknown = 0
Trigram_unknown = 0

Bigram_correct = [0, 0, 0]
Trigram_correct = [0, 0, 0]

Bigram_covered_correct = [0, 0, 0]
Trigram_covered_correct = [0, 0, 0]

print("\nEvaluating both models on the same positions...")

for Game_id, Moves in Test_games.items():
    Moves.sort(key=lambda x: x[0])
    Move_sequence = [Move for Ply, Move in Moves]

    for i in range(len(Move_sequence) - 2):
        Previous_move = Move_sequence[i + 1]
        Previous_two_moves = (Move_sequence[i], Move_sequence[i + 1])
        Actual_move = Move_sequence[i + 2]
        Total_predictions += 1

        if Previous_move in Bigram_counts:
            Bigram_top = [Move for Move, Count in Bigram_counts[Previous_move].most_common(5)]

            for j, K in enumerate([1, 3, 5]):
                if Actual_move in Bigram_top[:K]:
                    Bigram_correct[j] += 1
                    Bigram_covered_correct[j] += 1
        else:
            Bigram_unknown += 1

        if Previous_two_moves in Trigram_counts:
            Trigram_top = [Move for Move, Count in Trigram_counts[Previous_two_moves].most_common(5)]

            for j, K in enumerate([1, 3, 5]):
                if Actual_move in Trigram_top[:K]:
                    Trigram_correct[j] += 1
                    Trigram_covered_correct[j] += 1
        else:
            Trigram_unknown += 1

#Results
print("\n========== FAIR MODEL COMPARISON ==========")
print("Test games:", len(Test_games))
print("Common test predictions:", Total_predictions)

for Model_name, Unknown in [("Bigram", Bigram_unknown), ("Trigram", Trigram_unknown)]:
    Coverage = ((Total_predictions - Unknown) / Total_predictions) * 100
    print("\n", Model_name)
    print("Unknown contexts:", Unknown)
    print(f"Coverage: {Coverage:.2f}%")
    if Model_name == "Bigram":
        Correct = Bigram_correct
    else:
        Correct = Trigram_correct

    for j, K in enumerate([1, 3, 5]):
        Accuracy = (Correct[j] / Total_predictions) * 100
        Covered_count = Total_predictions - Unknown
        if Covered_count > 0:
            Covered_accuracy = (Correct[j] / Covered_count) * 100
        else:
            Covered_accuracy = 0

        print(f"Top-{K} overall accuracy: {Accuracy:.2f}%")
        print(f"Top-{K} covered accuracy: {Covered_accuracy:.2f}%")
print("\n===========================================")
