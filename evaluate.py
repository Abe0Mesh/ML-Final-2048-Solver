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
    names = []
    mean_scores = []
    for r in results:
        names.append(r["name"])
        mean_scores.append(r["mean_score"])

    colors = ["gray", "steelblue", "seagreen", "darkorange"]
    plt.figure(figsize=(8, 4.5))
    plt.bar(names, mean_scores, color=colors[:len(names)])

    top = max(mean_scores)
    for i in range(len(mean_scores)):
        score = mean_scores[i]
        plt.text(i, score + top * 0.02, f"{score:.0f}", ha="center")

    plt.ylabel("Mean Final Score")
    plt.title("2048 Agent Comparison (100 Games Each)")
    plt.ylim(0, top * 1.15)
    plt.tight_layout()
    plt.savefig("results/mean_data_comparison", dpi=200)
    plt.close()

if __name__ == "__main__":

    model_random = train_model(csv_path="data/games_50k_random.csv")
    model_heuristic = train_model(csv_path="data/games_50k_heuristic.csv")


    results = [
        run_agent(RandomAgent(), "Random", num_games=100),
        run_agent(ExpectimaxAgent(depth=2), "Heuristic\nExpectimax", num_games=100),
        run_agent(ExpectimaxAgent(depth=2, model=model_random, max_chance_samples=2), "ML Expectimax\n(Random Data)", num_games=100),
        run_agent(ExpectimaxAgent(depth=2, model=model_heuristic, max_chance_samples=2), "ML Expectimax\n(Heuristic Data)", num_games=100),
    ]
    plot_result(results)
