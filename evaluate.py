import time
import matplotlib.pyplot as plt
from game2048 import Game2048
from agents import RandomAgent, ExpectimaxAgent
from train_model import make_dataset, train_model

def run_agent(agent, name, num_games=100):
    scores = []
    max_tiles = []
    move_time = []
    win_count = 0

    for i in range(num_games):
        game = Game2048()
        while not game.is_game_over():
            cur_time = time.time()
            cur_move = agent.choose_move(game)
            move_time.append(time.time() - cur_time) 
            game.move(cur_move)

        scores.append(game.score)
        max_tile = game.get_max_tile()
        max_tiles.append(max_tile)
        if max_tile >= 2048:
            win_count += 1

    mean_score = sum(scores) / num_games
    win_rate = (win_count / num_games) * 100
    mean_time = (sum(move_time) / len(move_time)) * 1000
    print(
        f"{name}\n"
        f"Win Rate: {win_rate}\n"
        f" Mean Score: {mean_score}\n"
        f"Max Tile: {max(max_tiles)}\n"
        f"Time per move: {mean_time:.2f} ms"
        )

    return {"name": name, "scores": scores, "max_tiles": max_tiles, "win_rate": win_rate, "mean_score": mean_score, "mean_time_ms": mean_time}


def plot_result(results):
    names = [r["name"] for r in results]
    mean_scores = [r["mean_score"] for r in results]

    plt.bar(names, mean_scores, color=["gray", "blue", "green"])
    plt.ylabel("Mean Final Score")
    plt.title("2048 Agent Comparison (100 games each)")
    plt.tight_layout()
    plt.savefig("results/mean_score_comparison.png", dpi=200)
    plt.close()

if __name__ == "__main__":
    model = train_model()
    results = [
        run_agent(RandomAgent(), "Random Agent", num_games=100), # Random Agent
        run_agent(ExpectimaxAgent(depth=2, max_chance_samples=2), "Heuristic Expectimax", num_games=100), # Expectimax w/ herustic
        run_agent(ExpectimaxAgent(depth=2, model=model, max_chance_samples=2), "ML Expectimax (Random Forest)", num_games=100) # Expectimax w/ RF
    ]
    plot_result(results)
