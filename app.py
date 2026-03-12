import tkinter as tk
from ai_logic import AIPlayer
ai = AIPlayer()
user_score = 0
computer_score = 0
def determine_winner(user, computer):
    if user == computer:
        return "Draw"
    if (user == "rock" and computer == "scissors") or \
       (user == "paper" and computer == "rock") or \
       (user == "scissors" and computer == "paper"):
        return "User"
    return "Computer"
def play(user_move):
    global user_score, computer_score
    computer_move = ai.counter_move()
    ai.update_history(user_move)
    result = determine_winner(user_move, computer_move)
    if result == "User":
        user_score += 1
    elif result == "Computer":
        computer_score += 1
    result_label.config(
        text=f"User: {user_move} | Computer: {computer_move}\nResult: {result}"
    )
    score_label.config(
        text=f"Score  User: {user_score}  Computer: {computer_score}"
    )
def restart_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    ai.user_moves.clear()
    result_label.config(text="")
    score_label.config(text="Score  User: 0  Computer: 0")
root = tk.Tk()
root.title("AI Rock Paper Scissors")
root.geometry("420x380")
title = tk.Label(root, text="Rock Paper Scissors AI", font=("Arial", 18))
title.pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)
score_label = tk.Label(root, text="Score  User: 0  Computer: 0", font=("Arial", 12))
score_label.pack(pady=10)
frame = tk.Frame(root)
frame.pack(pady=20)
rock_btn = tk.Button(frame, text="Rock", width=10, command=lambda: play("rock"))
rock_btn.grid(row=0, column=0, padx=10)
paper_btn = tk.Button(frame, text="Paper", width=10, command=lambda: play("paper"))
paper_btn.grid(row=0, column=1, padx=10)
scissors_btn = tk.Button(frame, text="Scissors", width=10, command=lambda: play("scissors"))
scissors_btn.grid(row=0, column=2, padx=10)
restart_btn = tk.Button(root, text="Restart Game", bg="red", fg="white", command=restart_game)
restart_btn.pack(pady=20)
root.mainloop()