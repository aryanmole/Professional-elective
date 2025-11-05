import tkinter as tk
import math

board = [[' ' for _ in range(3)] for _ in range(3)]

def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] != ' ':
            return row[0]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != ' ':
            return board[0][col]
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]
    return None

def is_full(board):
    for row in board:
        if ' ' in row:
            return False
    return True

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == 'O': 
        return 1
    elif winner == 'X':  
        return -1
    elif is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    score = minimax(board, depth + 1, False)
                    board[i][j] = ' '
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    score = minimax(board, depth + 1, True)
                    board[i][j] = ' '
                    best_score = min(score, best_score)
        return best_score

def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                score = minimax(board, 0, False)
                board[i][j] = ' '
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move

# ----- GUI -----
root = tk.Tk()
root.title("Tic Tac Toe - AI (Minimax)")

buttons = [[None for _ in range(3)] for _ in range(3)]

def update_board():
    for i in range(3):
        for j in range(3):
            buttons[i][j]['text'] = board[i][j]

def check_end():
    winner = check_winner(board)
    if winner:
        result = f"{'You' if winner == 'X' else 'AI'} win!"
        end_game(result)
    elif is_full(board):
        end_game("It's a draw!")

def end_game(msg):
    label.config(text=msg)
    for i in range(3):
        for j in range(3):
            buttons[i][j]['state'] = 'disabled'

def player_move(i, j):
    if board[i][j] == ' ':
        board[i][j] = 'X'
        update_board()
        check_end()
        if not check_winner(board) and not is_full(board):
            ai_move()

def ai_move():
    move = best_move(board)
    if move:
        board[move[0]][move[1]] = 'O'
        update_board()
        check_end()

def reset_game():
    global board
    board = [[' ' for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            buttons[i][j]['text'] = ' '
            buttons[i][j]['state'] = 'normal'
    label.config(text="You are X | AI is O")

label = tk.Label(root, text="You are X | AI is O", font=('Arial', 14))
label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

for i in range(3):
    for j in range(3):
        buttons[i][j] = tk.Button(frame, text=' ', font=('Arial', 20), width=5, height=2,
                                  command=lambda i=i, j=j: player_move(i, j))
        buttons[i][j].grid(row=i, column=j)

reset_btn = tk.Button(root, text="Restart Game", font=('Arial', 12), command=reset_game)
reset_btn.pack(pady=10)

root.mainloop()

