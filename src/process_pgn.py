import chess
import chess.pgn
import csv
from pathlib import Path

Project_dir = Path(__file__).resolve().parent.parent
Input_file = Project_dir / "data" / "raw data" / "sample.pgn"
Output_file = Project_dir / "data" / "processed data" / "moves.csv"
Output_file.parent.mkdir(parents=True, exist_ok=True)

game_count = 0
move_count = 0

with open(Input_file, "r", encoding="utf-8") as pgn_file, \
     open(Output_file, "w", newline="", encoding="utf-8") as csv_file:
    columns = [
        "game_id",
        "ply",
        "move_number",
        "color",
        "san",
        "uci",
        "fen_before",
        "white_elo",
        "black_elo",
        "result"
    ]

    writer = csv.DictWriter(csv_file, fieldnames=columns)
    writer.writeheader()
    while True:
        game = chess.pgn.read_game(pgn_file)
        if game is None:
            break
        if game.errors:
            print("Skipping a game because it contains errors.")
            continue

        board = game.board()
        game_count += 1

        for ply, move in enumerate(game.mainline_moves(), start=1):
            fen_before = board.fen()

            # Convert move to SAN and UCI(origin to destination square)
            san_move = board.san(move)
            uci_move = move.uci()
            color = "White" if board.turn == chess.WHITE else "Black"
            writer.writerow({
                "game_id": game_count,
                "ply": ply,
                "move_number": board.fullmove_number,
                "color": color,
                "san": san_move,
                "uci": uci_move,
                "fen_before": fen_before,
                "white_elo": game.headers.get("WhiteElo", ""),
                "black_elo": game.headers.get("BlackElo", ""),
                "result": game.headers.get("Result", "*")
            })
            board.push(move)
            move_count += 1

print("\nPGN processing completed!")
print("Games processed:", game_count)
print("Total moves extracted:", move_count)
print("Output saved to:", Output_file)
