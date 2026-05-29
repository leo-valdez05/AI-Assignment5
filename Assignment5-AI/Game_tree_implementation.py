import math
import random

class BoardGame:
    def __init__(self):
        self.board = [" " for _ in range(9)]

    def display(self):
        for i in range(0, 9, 3):
            print(self.board[i], "|", self.board[i + 1], "|", self.board[i + 2])
            if i < 6:
                print("---------")

    def moves(self):
        return [i for i in range(9) if self.board[i] == " "]

    def winner(self, player):
        wins = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        return any(all(self.board[i] == player for i in line) for line in wins)

    def full(self):
        return " " not in self.board

    def minimax(self, is_max):
        if self.winner("O"):
            return 1
        if self.winner("X"):
            return -1
        if self.full():
            return 0

        if is_max:
            best = -100
            for move in self.moves():
                self.board[move] = "O"
                score = self.minimax(False)
                self.board[move] = " "
                best = max(best, score)
            return best
        else:
            best = 100
            for move in self.moves():
                self.board[move] = "X"
                score = self.minimax(True)
                self.board[move] = " "
                best = min(best, score)
            return best

    def alpha_beta(self, is_max, alpha, beta):
        if self.winner("O"):
            return 1
        if self.winner("X"):
            return -1
        if self.full():
            return 0

        if is_max:
            best = -100
            for move in self.moves():
                self.board[move] = "O"
                score = self.alpha_beta(False, alpha, beta)
                self.board[move] = " "
                best = max(best, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            return best
        else:
            best = 100
            for move in self.moves():
                self.board[move] = "X"
                score = self.alpha_beta(True, alpha, beta)
                self.board[move] = " "
                best = min(best, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
            return best

    def evaluate_heuristic(self):
        lines = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        score = 0
        for line in lines:
            o_count = sum(1 for i in line if self.board[i] == "O")
            x_count = sum(1 for i in line if self.board[i] == "X")
            empty_count = sum(1 for i in line if self.board[i] == " ")
            
            if o_count == 2 and empty_count == 1:
                score += 0.5
            elif x_count == 2 and empty_count == 1:
                score -= 0.5
        return score

    def heuristic_alpha_beta(self, depth, is_max, alpha, beta):
        if self.winner("O"):
            return 1
        if self.winner("X"):
            return -1
        if self.full():
            return 0
        if depth == 0:
            return self.evaluate_heuristic()

        if is_max:
            best = -100
            for move in self.moves():
                self.board[move] = "O"
                score = self.heuristic_alpha_beta(depth - 1, False, alpha, beta)
                self.board[move] = " "
                best = max(best, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            return best
        else:
            best = 100
            for move in self.moves():
                self.board[move] = "X"
                score = self.heuristic_alpha_beta(depth - 1, True, alpha, beta)
                self.board[move] = " "
                best = min(best, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
            return best

    def get_best_move(self, algo_choice):
        best_score = -100
        move_choice = -1
        
        for move in self.moves():
            self.board[move] = "O"
            
            if algo_choice == 1:
                score = self.minimax(False)
            elif algo_choice == 2:
                score = self.alpha_beta(False, -100, 100)
            elif algo_choice == 3:
                score = self.heuristic_alpha_beta(2, False, -100, 100)
                
            self.board[move] = " "
            if score > best_score:
                best_score = score
                move_choice = move
        return move_choice

class MCTSNode:
    def __init__(self, board_state, parent=None, last_move=None):
        self.board = list(board_state)
        self.parent = parent
        self.last_move = last_move
        self.children = []
        self.wins = 0
        self.visits = 0
        self.untried_moves = [i for i in range(9) if board_state[i] == " "]

def check_win(board, player):
    wins = [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]
    return any(all(board[i] == player for i in line) for line in wins)

def run_mcts(root_board, iterations=500):
    root = MCTSNode(root_board)
    
    for _ in range(iterations):
        node = root
        temp_board = list(node.board)
        
        while not node.untried_moves and node.children:
            node = max(node.children, key=lambda c: (c.wins / c.visits) + math.sqrt(2 * math.log(node.visits) / c.visits))
            temp_board[node.last_move] = "O" if temp_board.count("O") <= temp_board.count("X") else "X"
            
        if node.untried_moves:
            move = random.choice(node.untried_moves)
            node.untried_moves.remove(move)
            player = "O" if temp_board.count("O") <= temp_board.count("X") else "X"
            temp_board[move] = player
            child_node = MCTSNode(temp_board, parent=node, last_move=move)
            node.children.append(child_node)
            node = child_node
            
        sim_board = list(temp_board)
        current_turn = "O" if sim_board.count("O") <= sim_board.count("X") else "X"
        while " " in sim_board and not check_win(sim_board, "O") and not check_win(sim_board, "X"):
            available = [i for i in range(9) if sim_board[i] == " "]
            sim_board[random.choice(available)] = current_turn
            current_turn = "X" if current_turn == "O" else "O"
            
        result = 0
        if check_win(sim_board, "O"):
            result = 1
        elif check_win(sim_board, "X"):
            result = -1
            
        while node is not None:
            node.visits += 1
            node.wins += result
            node = node.parent
            
    return max(root.children, key=lambda c: c.visits).last_move

def play_game():
    print("Choose AI Algorithm:")
    print("1. Minimax Search")
    print("2. Alpha-Beta Search")
    print("3. Heuristic Alpha-Beta Search")
    print("4. Monte-Carlo Tree Search")
    algo = int(input("Enter choice (1-4): "))
    
    match = BoardGame()
    
    while True:
        match.display()
        move = int(input("Enter move (0-8): "))
        if match.board[move] == " ":
            match.board[move] = "X"
            
        if match.winner("X"):
            match.display()
            print("Player wins")
            break
        if match.full():
            match.display()
            print("Draw")
            break
            
        if algo in [1, 2, 3]:
            ai = match.get_best_move(algo)
        else:
            ai = run_mcts(match.board)
            
        match.board[ai] = "O"
        
        if match.winner("O"):
            match.display()
            print("AI wins")
            break
        if match.full():
            match.display()
            print("Draw")
            break

play_game()