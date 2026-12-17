import random
import numpy as np
from game2048 import Game2048

EMPTY = 0


class RandomAgent:
    def choose_move(self, game):
        return random.choice(game.get_valid_moves())

def heuristic_eval(game):
    empty, ordering, diff, corner, merges, cur_score = game.extract_data()
    # weights (200, 150, 500, 100)
    return (empty * 250) + (ordering * 150)  + (corner * 500) + (merges * 100) - diff    


class ExpectimaxAgent:
    def __init__(self, depth=2, eval_fn=heuristic_eval, model=None, max_chance_samples=4):
        self.depth = depth
        self.max_chance_samples = max_chance_samples
        self.model = model
        self.eval_fn = eval_fn

    def evaluate(self, game):
        if self.model is not None:
            # Just RF atp 
            features = np.array([game.extract_data()])
            return float(self.model.predict(features)[0]) 
        return self.eval_fn(game)


    def choose_move(self, game):
        valid_moves = game.get_valid_moves()
        best_move = valid_moves[0]
        best_val = -9999999999

        for move in valid_moves:
            new_board, gain = game.shift_board(move)
            next_game = Game2048(board=new_board, score=game.score + gain) # DFS search down possibly game paths
            val = self.chance_node(next_game, self.depth - 1)
            if val > best_val:
                best_val = val
                best_move = move
        return best_move

    def max_node(self, game, depth):
        if depth == 0 or game.is_game_over():
            return self.evaluate(game)
        
        best_val = -9999999999
        for move in game.get_valid_moves():
            new_board, gain = game.shift_board(move)
            next_game = Game2048(board=new_board, score=game.score + gain)
            val = self.chance_node(next_game, depth - 1)

            if val > best_val:
                best_val = val

        return best_val

    def chance_node(self, game, depth):
        if depth == 0:
            return self.evaluate(game)
        
        empty = []
        for r in range(4):
            for c in range(4):
                if game.board[r][c] == EMPTY:
                    empty.append((r, c))

        if not empty:
            return self.evaluate(game)

        if len(empty) > self.max_chance_samples:
            empty = empty[:self.max_chance_samples]  
        
        expected = 0.0
        for r, c in empty:
            game_2 = Game2048(board=game.board, score=game.score)
            game_2.board[r][c] = 2
            expected += 0.9 * self.max_node(game_2, depth - 1)

            game_4 = Game2048(board=game.board, score=game.score)
            game_4.board[r][c] = 4
            expected += 0.1 * self.max_node(game_4, depth - 1)

        return expected / len(empty)
