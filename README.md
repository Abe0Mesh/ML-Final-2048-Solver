# Machine Learning 2048 Solver
**Authors:** Abraham Meshesha & James Cross

## Dependencies
- `Python 3`
- `numpy`
- `pandas`
- `scikit-learn`
- `matplotlib`

Install dependencies:
```bash
pip install numpy pandas scikit-learn matplotlib
```

## How to Run
1. Generate the 50,000 row dataset (`data/games_50k_'insert-agent-type'.csv`) and train the Random Forest model with it:
```bash
python3 train_model.py
```

2. Run the 100 game evaluation using all three agents (Random, Heuristic Expectimax, Random Forest Expectimax) and generate the comparison plot (`results/mean_data_comparison.png`):
```bash
python3 evaluate.py
```
