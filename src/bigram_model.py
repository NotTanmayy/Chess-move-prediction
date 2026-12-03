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

Bigram_counts = defaultdict(Counter)
Total_transitions = 0

for Game_id, Moves in Games.items():
    Moves.sort(key=lambda x: x[0])
    Move_sequence = [Move for Ply, Move in Moves]

    for i in range(len(Move_sequence) - 1):
        Previous_move = Move_sequence[i]
        Next_move = Move_sequence[i + 1]
        Bigram_counts[Previous_move][Next_move] += 1
        Total_transitions += 1
        
print("Bigram model training completed!")
print("Games used:", len(Games))
print("Transitions learned:", Total_transitions)

def Predict_next_move(Previous_move):
    Previous_move = Previous_move.strip().lower()
    if Previous_move not in Bigram_counts:
        print("This move was not found in our training data.")
        return

    Predictions = Bigram_counts[Previous_move]
    print("\nPrevious move:", Previous_move)
    print("\nTop predicted next moves:")
    Total = sum(Predictions.values())

    for Move, Count in Predictions.most_common(5):
        Probability = (Count / Total) * 100
        print(f"{Move}: {Probability:.2f}% " f"({Count} occurrences)")

while True:
    User_move = input("\nEnter a previous UCI move (or 'exit'): ")
    if User_move.lower() == "exit":
        print("Exiting model.")
        break

    Predict_next_move(User_move)
