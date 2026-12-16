# 2048 ML Solver — Project References & Reuse Tracker

## 1. Class Slide References (for Report & Presentation)
- **Adversarial & Stochastic Search (`10. Adversarial Search.pptx`, `11. Adversarial Search II.pptx`):**
  - **Expectimax vs. Minimax:** Minimax assumes an adversarial opponent; 2048 is stochastic, so `min` nodes are replaced with **chance nodes** (`0.9 * val(2) + 0.1 * val(4)`).
  - **Depth-Limited Search + Leaf Evaluation:** 2048 has $>10^{16}$ configurations, so we use a depth cutoff (`depth=2` or `3`) and evaluate leaf nodes with a heuristic (baseline) or trained ML model.
- **Supervised Regression & Evaluation (`17. Linear Regression.pptx`, `18. Model Evaluation I.pptx`):**
  - **MSE, MAE, $R^2$:** Evaluate `RandomForestRegressor` predictions of Final Score on held-out test states.
  - **Feature Engineering:** 5 board features (empty tiles, tile ordering/monotonicity, neighbor difference, max tile in corner, possible merges) convert a 4×4 grid into tabular features.
- **Model Selection & Generalization (`19. Model Selection and Generalization Technique.pptx`):**
  - **Train/Test Split:** Verify Random Forest generalizes to unseen board states.
  - **Bias–Variance Tradeoff:** Random Forest averages multiple trees (bagging) to reduce variance vs. a single Decision Tree, and does not require feature scaling.

## 2. Reusable Code & Patterns
- **HW4 (Connect 4):** Depth-limited `minimax` tree structure $\rightarrow$ adapted to `expectimax` with chance nodes.
- **HW6 (`Regression.ipynb`):** `scikit-learn` `train_test_split`, regression model fitting/evaluation, and `matplotlib` plotting patterns.
- **DSA Final (`DSA_Final_Proj`):** Conceptual understanding of Random Forest ensembles (we use `sklearn.ensemble.RandomForestRegressor` in code since 2048 requires regression on Final Score).

## 3. What Must Be Implemented
- `game2048.py`: 4×4 2048 engine (slide/merge, random 2/4 spawn, valid moves, game over) + 5-feature extractor.
- `agents.py`: Random Agent, Heuristic Expectimax (baseline), and ML Expectimax (loads trained Random Forest).
- `train_model.py`: Simulates games to generate ~50k board-state rows in CSV, trains/evaluates `RandomForestRegressor`, saves model.
- `evaluate.py`: Runs 100+ games per agent, logs Win Rate, Max Tile Spread, Mean Final Score, Mean Decision Time, and generates comparison plots.
