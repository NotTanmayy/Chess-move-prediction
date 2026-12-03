# Comparative Analysis of Bigram and Trigram Statistical Models for Human Chess Move Prediction

This project compares Bigram and Trigram statistical models for predicting human chess moves from preceding move sequences.

## Research objective

The experiment compares the predictive value of the immediately preceding move (Bigram) with the two preceding moves (Trigram), using human chess games in the 1000–1099 Elo rating range.

## Dataset

The project uses the **Maia KDD Testing Set** from CSSLab, University of Toronto. The source dataset is not included in this repository. Obtain it from its original source and follow its applicable terms before using it.

Both players must have Elo ratings from **1000 through 1099**. The filtered dataset used for the reported experiment contains:

- **9,793 games**
- **545,834 move records**
- Retained columns: \`game_id\`, \`move_ply\`, \`move\`, \`board\`, \`active_elo\`, \`opponent_elo\`, and \`time_control\`

The data was validated for missing values and move-index ordering. It was split by whole game into training and test sets using an 80:20 split and random seed 42:

- Training: 7,834 games
- Test: 1,959 games

Put the source file named \`maia-chess-testing-set.csv.bz2\` in \`data/raw data/\`. Generated CSV files belong in \`data/processed data/\` and are intentionally excluded from Git.

## Models

### Bigram

The Bigram model estimates the next-move probability from the immediately previous move:

\[
P(m_t \mid m_{t-1}) =
\frac{C(m_{t-1},m_t)}
{\sum_j C(m_{t-1},m_j)}
\]

### Trigram

The Trigram model estimates the next-move probability from the two immediately previous moves:

\[
P(m_t \mid m_{t-2},m_{t-1}) =
\frac{C(m_{t-2},m_{t-1},m_t)}
{\sum_j C(m_{t-2},m_{t-1},m_j)}
\]

## Results

Both models are compared on the same test positions. The measures are Top-1, Top-3, and Top-5 accuracy, plus context coverage.

| Metric | Bigram | Trigram |
|---|---:|---:|
| Top-1 accuracy | 7.63% | 9.42% |
| Top-3 accuracy | 15.66% | 16.20% |
| Top-5 accuracy | 20.19% | 19.38% |
| Coverage | approximately 100.00% | 67.52% |
| Top-1 accuracy on covered contexts | 7.63% | 13.95% |
| Top-3 accuracy on covered contexts | 15.66% | 23.99% |
| Top-5 accuracy on covered contexts | 20.19% | 28.71% |

### Prediction accuracy

![Bigram and Trigram prediction accuracy](results/accuracy_comparison.svg)

### Model coverage

![Bigram and Trigram model coverage](results/coverage_comparison.svg)

These are the recorded results of the current experiment. The fair comparison is produced by \`src/compare_statistical_models.py\`. The script \`src/generate_results.py\` currently writes the recorded summary values to CSV and generates PNG charts; it does not automatically read the evaluation script's console output.

## Running the project

Use Python and install the dependencies from the repository root:

\`\`\`bash
pip install -r requirements.txt
\`\`\`

Place \`maia-chess-testing-set.csv.bz2\` inside \`data/raw data/\`, then run the main experiment scripts from the repository root in this order:

\`\`\`bash
python src/inspect_dataset.py
python src/check_rating_groups.py
python src/prepare_dataset.py
python src/verify_dataset.py
python src/split_dataset.py
python src/compare_statistical_models.py
python src/generate_results.py
\`\`\`

The first two inspection scripts are optional. The standalone scripts \`src/evaluate_bigram.py\` and \`src/evaluate_trigram.py\` evaluate each model separately; use \`src/compare_statistical_models.py\` for the fair, same-position comparison reported above.

## Additional exploratory scripts

\`src/process_pgn.py\`, \`src/bigram_model.py\`, and \`src/trigram_model.py\` are an earlier small PGN-based prototype. They expect a sample PGN file at \`data/raw data/sample.pgn\` and are separate from the Maia KDD dataset experiment.

## Limitations

The models use sequences of consecutive UCI moves as statistical tokens. They do not evaluate the full board position when ranking predictions and do not enforce chess move legality. The current implementation has no smoothing or backoff for unseen contexts. Therefore, the results describe move-sequence transition models, not a complete legal chess engine or a board-aware move predictor.

## Project structure

\`\`\`text
.
├── data/
│   ├── raw data/          # Source dataset (not committed)
│   └── processed data/    # Generated CSV files (not committed)
├── src/                   # Python scripts
├── results/               # Comparison table and charts
├── requirements.txt
└── README.md
\`\`\`

## References

- McIlroy-Young, R., Sen, S., Kleinberg, J., & Anderson, A. (2020). *Aligning Superhuman AI with Human Behavior: Chess as a Model System*.
- CSSLab, University of Toronto. *Maia KDD Testing Set* (dataset).
