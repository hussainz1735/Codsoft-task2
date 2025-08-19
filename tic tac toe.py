# tictactoe_ai.py
import math

WIN_COMBOS = [
    (0,1,2),(3,4,5),(6,7,8),  # rows
    (0,3,6),(1,4,7),(2,5,8),  # cols
    (0,4,8),(2,4,6)           # diagonals
]

def print_board(board):
    # Show numbers for empty cells (1-9) to make input easy
    for r in range(3):
        row = []
        for c in range(3):
            v = board[3*r + c]
            row.append(v if v != ' ' else str(3*r + c + 1))
        print(' | '.join(row))
        if r < 2:
            print('---------')
    print()

def check_winner(board):
    for a,b,c in WIN_COMBOS:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    return None

def is_draw(board):
    return all(cell != ' ' for cell in board) and check_winner(board) is None

def available_moves(board):
    return [i for i,cell in enumerate(board) if cell == ' ']

def minimax(board, depth, is_maximizing, ai, human, alpha=-math.inf, beta=math.inf):
    """
    Returns score for the current board from AI's perspective.
    Score: AI win -> (10 - depth), Human win -> (depth - 10), Draw -> 0
    Depth is used so earlier wins are preferred.
    Uses alpha-beta pruning.
    """
    winner = check_winner(board)
    if winner == ai:
        return 10 - depth
    elif winner == human:
        return depth - 10
    elif is_draw(board):
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for move in available_moves(board):
            board[move] = ai
            eval = minimax(board, depth+1, False, ai, human, alpha, beta)
            board[move] = ' '
            if eval > max_eval:
                max_eval = eval
            alpha = max(alpha, eval)
            if beta <= alpha:
                break  # prune
        return max_eval
    else:
        min_eval = math.inf
        for move in available_moves(board):
            board[move] = human
            eval = minimax(board, depth+1, True, ai, human, alpha, beta)
            board[move] = ' '
            if eval < min_eval:
                min_eval = eval
            beta = min(beta, eval)
            if beta <= alpha:
                break  # prune
        return min_eval

def choose_best_move(board, ai, human):
    best_score = -math.inf
    best_move = None
    for move in available_moves(board):
        board[move] = ai
        score = minimax(board, 0, False, ai, human)
        board[move] = ' '
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def human_turn(board, human):
    while True:
        try:
            choice = int(input("Enter your move (1-9): ")) - 1
            if choice < 0 or choice > 8:
                print("Pick a number between 1 and 9.")
            elif board[choice] != ' ':
                print("Cell already taken. Choose another.")
            else:
                board[choice] = human
                break
        except ValueError:
            print("Invalid input. Enter a number 1-9.")

def main():
    print("Tic-Tac-Toe (Console) — Unbeatable AI using Minimax + Alpha-Beta")
    # Let player choose symbol
    human = ''
    while human not in ['X','O']:
        human = input("Choose your symbol (X goes first): ").upper()
    ai = 'O' if human == 'X' else 'X'

    # Let player choose who starts (if human picked O they might want to go first)
    current = 'human' if human == 'X' else 'ai'
    # Alternatively force human to start: current = 'human'

    board = [' '] * 9
    print_board(board)

    while True:
        if current == 'human':
            human_turn(board, human)
            print_board(board)
            winner = check_winner(board)
            if winner or is_draw(board):
                break
            current = 'ai'
        else:
            print("AI is thinking...")
            move = choose_best_move(board, ai, human)
            board[move] = ai
            print(f"AI moves to {move+1}")
            print_board(board)
            winner = check_winner(board)
            if winner or is_draw(board):
                break
            current = 'human'

    winner = check_winner(board)
    if winner == human:
        print("You win! Nice play.")
    elif winner == ai:
        print("AI wins. Try again — it's optimal.")
    else:
        print("It's a draw!")

if __name__ == "__main__":
    main()
