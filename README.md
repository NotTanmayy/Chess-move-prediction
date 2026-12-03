# Comparative Analysis of Bigram and Trigram Statistical Models for Human Chess Move Prediction

This project compares two statistical language-model approaches—Bigram and Trigram models—for predicting human chess moves from sequences of previous moves.

## Research objective

The goal is to compare how much predictive information is captured by the immediately preceding move (Bigram) versus the two preceding moves (Trigram), using human chess games from the 1000–1099 Elo rating range.

## Dataset

The experiment uses the **Maia KDD Testing Set** from the Chess and Machine Learning (CSSLab), University of Toronto.

The project filters games so that both players have Elo ratings from **1000 through 1099**. The retained move-level dataset contains:

- **9,793 games**
- **545,834 move records**
- Columns: `game_id`, `move_ply`, `move`, `board`, `active_elo`, `opponent_elo`, and `time_control`

The data was validated for missing values and move-index ordering. It was split by whole game into training and test sets using an 80:20 split and random seed 42:

- Training: 7,834 games
- Test: 1,959 games

### Dataset access

The source data is not included in this repository. Obtain it from the original CSSLab/Maia KDD Testing Set source and follow its applicable terms. Place the downloaded source file(s) in `data/raw data/` before running the preparation scripts. Do not commit the original dataset or generated move-level CSV files unless redistribution permission is confirmed.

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

## Evaluation

The models are compared on the same test positions. The reported measures are:

- **Top-1 accuracy:** whether the most likely predicted move is the actual move.
- **Top-3 accuracy:** whether the actual move appears among the three highest-ranked predictions.
- **Top-5 accuracy:** whether the actual move appears among the five highest-ranked predictions.
- **Coverage:** the proportion of evaluated positions for which the model has a previously observed context.

### Current fair-comparison results

| Metric | Bigram | Trigram |
|---|---:|---:|
| Top-1 accuracy | 7.63% | 9.42% |
| Top-3 accuracy | 15.66% | 16.20% |
| Top-5 accuracy | 20.19% | 19.38% |
| Coverage | approximately 100.00% | 67.52% |
| Top-1 accuracy on covered contexts | 7.63% | 13.95% |
| Top-3 accuracy on covered contexts | 15.66% | 23.99% |
| Top-5 accuracy on covered contexts | 20.19% | 28.71% |

These values are the recorded results of the current experiment. Re-run the evaluation scripts to reproduce them after placing the source dataset in the expected location.

## Important limitation

The models use sequences of consecutive UCI moves as statistical tokens. They do not evaluate the full chess position when ranking predictions, and they do not enforce chess move legality. Unseen contexts are not handled by a smoothing or backoff strategy in the current implementation. Results should therefore be interpreted as a comparison of move-sequence transition models, not as a complete legal chess engine or a board-aware move predictor.

## Project layout

```text
.
├── data/
│   ├── raw data/          # Downloaded source data (not committed)
│   └── processed data/    # Generated CSV data (not committed)
├── src/                   # Python source scripts
├── results/               # Evaluation tables and plots
└── README.md
```

## Running the project

The exact script sequence and command examples will be finalized once the source scripts are added to this repository. The project uses Python and Matplotlib for result visualizations. Some data-processing steps may also require the chess-related Python dependency used by the scripts.

## Reproducibility notes

- The game-level train/test split uses random seed 42.
- Keep all moves from a game in the same split to avoid leakage between training and testing.
- The final comparison evaluates both models on the same test positions.
- Do not compare the standalone preliminary Bigram and Trigram runs; use the shared-position comparison for the reported model comparison.

## References

- McIlroy-Young, R., Sen, S., Kleinberg, J., & Anderson, A. (2020). *Aligning Superhuman AI with Human Behavior: Chess as a Model System*.
- CSSLab, University of Toronto. *Maia KDD Testing Set* (dataset).
