import random
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from game2048 import Game2048 
from agents import RandomAgent, ExpectimaxAgent

FEATURE_COLS = ["empty_tiles", "sorted_rows_and_cols", "neighbor_diff", "max_in_corner", "possible_merges", "current_score"]



def make_dataset(target_rows=50000, csv_path="data/games_50k_heuristic.csv", heuristic_agent=True):
    rows = []
    games_played = 0
    if heuristic_agent:
        agent = ExpectimaxAgent()
    else:
        agent = RandomAgent()

    while len(rows) < target_rows:
        game = Game2048()
        game_states = []
        while not game.is_game_over():
            game_states.append(game.extract_data())
            cur_move = agent.choose_move(game)
            game.move(cur_move)

        for f in game_states:
            rows.append( f + [game.score]) 
        games_played += 1

    df = pd.DataFrame(rows[:target_rows], columns=FEATURE_COLS + ["final_score"])
    df.to_csv(csv_path, index=False)
    print(f"Created {len(df)} rows from {games_played} games and saved at {csv_path}")
    return df



def train_model(csv_path="data/games_50k_heuristic.csv"):
    df = pd.read_csv(csv_path)
    X = df[FEATURE_COLS].values
    y = df["final_score"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=30)
    model = RandomForestRegressor(n_estimators=50, max_depth=12, random_state=30, n_jobs=1, max_features=2)
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    print(f"MSE: {mean_squared_error(y_test, pred):.2f}")
    print(f"MAE: {mean_absolute_error(y_test, pred):.2f}")
    print(f"R2:  {r2_score(y_test, pred):.2f}")
    return model

if __name__ == "__main__":
    make_dataset(csv_path="data/games_50k_heuristic.csv", heuristic_agent=True)
    make_dataset(csv_path="data/games_50k_random.csv", heuristic_agent=False)
    print("Training using Expectimax heuristic")
    train_model(csv_path="data/games_50k_heuristic.csv") 
