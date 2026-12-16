import random
"""
2048 game rules.

Do not modify this file.

Adding:
    Spawns two tiles, each has 90% chance for 2, 10% chance for 4

Board representation:
    0 = Empty cell
    [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048] = possible cell

Board display:
    . = Empty cell
    X = Player 1
    O = Player 2
"""
ROWS = 4
COLS = 4
EMPTY = 0
START_TILE_VAL = [2,2,2,2,2,2,2,2,2,4]
START_TILE_CHOICE = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

def flip_on_side(board):
    # Flip on its side so we can shift cells
    new_board = []
    for c in range(ROWS):
        new_row = []
        for r in range(COLS):
            new_row.append(board[r][c])
        new_board.append(new_row)
    return new_board


def slide_left(row):
    tiles = [x for x in row if x != 0]
    merged = []
    score = 0
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]: 
            # combine adjacent like tiles together
            val = tiles[i] * 2
            merged.append(val)
            score += val 
            i += 2
        else:
            merged.append(tiles[i])
            i += 1
    merged += [0] * (4 - len(merged))
    return merged, score

class Game2048:
    def __init__(self, board=None, score=0):
        self.score = score

        if board is None:
            self.board = []
            for row in range(ROWS):
                self.board.append([EMPTY] * COLS)
            
            # need to assing 2 random board slots with
            start_tile_1 = random.choice(START_TILE_VAL)
            start_tile_1_pos = random.choice(START_TILE_CHOICE)

            start_tile_2 = random.choice(START_TILE_VAL)
            start_tile_2_pos = random.choice(START_TILE_CHOICE)

            while start_tile_1_pos == start_tile_2_pos:
                start_tile_2_pos = random.choice(START_TILE_CHOICE)

            self.board[(start_tile_1_pos // 4)][start_tile_1_pos % 4] = start_tile_1
            self.board[(start_tile_2_pos // 4)][start_tile_2_pos % 4] = start_tile_2

        else:
            self.board = []
            for row in board:
                self.board.append(row.copy())



    def shift_board(self, direction):
        board = [row.copy() for row in self.board]
        total_gain = 0
        new_board = []

        if direction == "left":
            for row in board:
                merged, gain = slide_left(row)
                new_board.append(merged)
                total_gain += gain
        elif direction == "right":
            for row in board:
                merged, gain = slide_left(row[::-1])
                new_board.append(merged[::-1])
                total_gain += gain
        elif direction == "up":
            board = flip_on_side(board)
            for row in board:
                merged, gain = slide_left(row)
                new_board.append(merged)
                total_gain += gain
            new_board = flip_on_side(new_board)
        elif direction == "down":
            board = flip_on_side(board)
            for row in board:
                merged, gain = slide_left(row[::-1])
                new_board.append(merged[::-1])
                total_gain += gain
            new_board = flip_on_side(new_board)

        return new_board, total_gain
        

    def add_tile(self):
        empty = []
        # Findign Empty slots
        for r in range(ROWS):
            for c in range(COLS):
                if self.board[r][c] == EMPTY:
                    empty.append((r, c)) 

        if not empty:
            return False

        r, c = random.choice(empty) 
        tile_val = random.choice(START_TILE_VAL)
        self.board[r][c] = tile_val
        
                    
    
    def move(self, direction):
        new_board, gain = self.shift_board(direction)

        if new_board == self.board:
            return False

        self.board = new_board
        self.score += gain
        self.add_tile()
        return True


    def get_valid_moves(self):
        valid = []
        for d in ("up", "down", "left", "right"):
            new_board, gain = self.shift_board(d)
            if new_board != self.board: 
                valid.append(d)
        return valid

    def is_game_over(self):
        return len(self.get_valid_moves()) == 0

    def get_max_tile(self):
        return max(max(row) for row in self.board)
    
    def extract_data(self):
        empty_tiles = 0
        possible_merges = 0
        neighbor_diff = 0
        max_tile = 0
        max_position = (0,0)

        for r in range(ROWS):
            for c in range(COLS):
                val = self.board[r][c]
                if val == EMPTY:
                    empty_tiles += 1
                if val > max_tile:
                    max_tile = val
                    max_position = (r, c)
                if r + 1 < ROWS:
                    neighbor_diff += abs(val - self.board[r + 1][c]) 
                    if val != 0 and val == self.board[r + 1][c]:
                        possible_merges +=1
                
                if c + 1 < COLS:
                    neighbor_diff += abs(val - self.board[r][c + 1]) 
                    if val != 0 and val == self.board[r][c + 1]:
                        possible_merges +=1

        if max_position in [(0,0), (0,3), (3,0), (3,3)]:
            max_in_corner = 1
        else:
            max_in_corner = 0

        sorted_rows_and_cols = 0 # 
        for r in range(ROWS):
            if self.board[r] == sorted(self.board[r]) or self.board[r] == sorted(self.board[r], reverse=True):
                sorted_rows_and_cols += 1
        
        
        for c in range(COLS):
            col = [self.board[r][c] for r in range(ROWS)]
            if col == sorted(self.board[c]) or col == sorted(self.board[c], reverse=True):
                sorted_rows_and_cols += 1


        return [empty_tiles, sorted_rows_and_cols, neighbor_diff, max_in_corner, possible_merges]
