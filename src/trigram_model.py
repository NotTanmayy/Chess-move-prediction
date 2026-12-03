import csv
from pathlib import Path
from collections import defaultdict, Counter

Project_dir = Path(__file__).resolve().parent.parent
Input_file = Project_dir / "data" / "processed data" / "moves.csv"

Games = defaultdict(list)

with open(Input_file, "r", encoding="utf-8") as File:
    Reader = csv.DictReader(File)
    for Row in Reader:
        Game_id = Row["game_id"]
        Ply = int(Row["ply"])
        Move = Row["uci"]
        Games[Game_id].append((Ply, Move))

Trigram_counts = defaultdict(Counter)
Total_transitions = 0

for Game_id, Moves in Games.items():
    Moves.sort(key=lambda x: x[0])
    Move_sequence = [Move for Ply, Move in Moves]
    for i in range(len(Move_sequence) - 2):
        Previous_two_moves = (
            Move_sequence[i],
            Move_sequence[i + 1])
        
        Next_move = Move_sequence[i + 2]

        Trigram_counts[Previous_two_moves][Next_move] += 1
        Total_transitions += 1

print("Trigram model training completed!")
print("Games used:", len(Games))
print("Transitions learned:", Total_transitions)


def Predict_next_move(Previous_move_1, Previous_move_2):
    Previous_two_moves = (Previous_move_1.strip().lower(), Previous_move_2.strip().lower())

    if Previous_two_moves not in Trigram_counts:
        print("This move sequence was not found in our training data.")
        return

    Predictions = Trigram_counts[Previous_two_moves]

    print("\nPrevious moves:", Previous_two_moves)
    print("\nTop predicted next moves:")

    Total = sum(Predictions.values())

    for Move, Count in Predictions.most_common(5):
        Probability = (Count / Total) * 100
        print(f"{Move}: {Probability:.2f}% ({Count} occurrences)")


while True:
    Previous_move_1 = input("\nEnter the first previous UCI move (or 'exit'): ")
    if Previous_move_1.lower() == "exit":
        print("Exiting model.")
        break

    Previous_move_2 = input("Enter the second previous UCI move: ")
    Predict_next_move(Previous_move_1, Previous_move_2)
