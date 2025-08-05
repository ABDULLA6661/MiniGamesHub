import tkinter as tk
from tkinter import messagebox
import random
root = tk.Tk()
root.title("Your Games")
root.geometry("600x400")
root.configure(bg="black")
title = tk.Label(
    root,
    text="THE GAME",
    font=("Courier", 32, "bold"),
    fg="white",
    bg="black"
)
title.pack(pady=40)
def return_to_main():
    root.deiconify()
def game_over_window(parent, return_home_callback, restart_callback):
    response = messagebox.askquestion("Game Over", "هل تريد العودة إلى الشاشة الرئيسية؟")
    parent.destroy()
    if response == "yes":
        return_home_callback()
    else:
        restart_callback()
def launch_game(game_name, game_function):
    root.withdraw()
    game_window = tk.Toplevel()
    game_window.title(game_name)
    game_window.geometry("600x400")
    game_window.configure(bg="black")
    game_window.protocol("WM_DELETE_WINDOW", lambda: game_over_window(game_window, return_to_main,
                                                                      lambda: launch_game(game_name, game_function)))
    game_function(game_window, return_to_main)
def play_xo(parent, back_callback):
    parent.destroy()
    xo_window = tk.Toplevel()
    xo_window.title("XO Game")
    xo_window.geometry("300x350")
    xo_window.configure(bg="black")
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = "X"
    def check_winner():
        for i in range(3):
            if board[i][0] == board[i][1] == board[i][2] != ' ':
                return True
            if board[0][i] == board[1][i] == board[2][i] != ' ':
                return True
        if board[0][0] == board[1][1] == board[2][2] != ' ':
            return True
        if board[0][2] == board[1][1] == board[2][0] != ' ':
            return True
        return False
    def on_click(row, col):
        nonlocal current_player
        if board[row][col] == ' ':
            buttons[row][col].config(text=current_player)
            board[row][col] = current_player
            if check_winner():
                game_over_window(xo_window, back_callback, lambda: launch_game("XO", play_xo))
                return
            current_player = "O" if current_player == "X" else "X"
    buttons = []
    for i in range(3):
        row_buttons = []
        for j in range(3):
            btn = tk.Button(
                xo_window,
                text=" ",
                font=("Arial", 24),
                width=4,
                height=2,
                command=lambda r=i, c=j: on_click(r, c),
                bg="white"
            )
            btn.grid(row=i, column=j, padx=5, pady=5)
            row_buttons.append(btn)
        buttons.append(row_buttons)
def play_snake(parent, back_callback):
    parent.destroy()
    snake_window = tk.Toplevel()
    snake_window.title("Snake Game")
    snake_window.geometry("600x400")
    snake_window.configure(bg="black")
    canvas = tk.Canvas(snake_window, bg="black", width=600, height=400)
    canvas.pack()
    snake = [[100, 100], [90, 100], [80, 100]]
    food = [random.randint(1, 59) * 10, random.randint(1, 39) * 10]
    direction = "Right"
    def move_snake():
        nonlocal direction, food
        head = snake[0].copy()
        if direction == "Right":
            head[0] += 10
        elif direction == "Left":
            head[0] -= 10
        elif direction == "Up":
            head[1] -= 10
        elif direction == "Down":
            head[1] += 10
        if head in snake or head[0] < 0 or head[0] >= 600 or head[1] < 0 or head[1] >= 400:
            game_over_window(snake_window, back_callback, lambda: launch_game("Snake", play_snake))
            return
        snake.insert(0, head)
        if head == food:
            food = [random.randint(1, 59) * 10, random.randint(1, 39) * 10]
        else:
            snake.pop()
        canvas.delete("all")
        canvas.create_rectangle(food[0], food[1], food[0] + 10, food[1] + 10, fill="red")
        for segment in snake:
            canvas.create_rectangle(segment[0], segment[1], segment[0] + 10, segment[1] + 10, fill="green")
        snake_window.after(100, move_snake)
    def change_direction(event):
        nonlocal direction
        key = event.keysym
        if (key == "Right" and direction != "Left") or \
                (key == "Left" and direction != "Right") or \
                (key == "Up" and direction != "Down") or \
                (key == "Down" and direction != "Up"):
            direction = key
    snake_window.bind("<KeyPress>", change_direction)
    snake_window.focus_set()
    move_snake()
def play_pong(parent, back_callback):
    parent.destroy()
    pong_window = tk.Toplevel()
    pong_window.title("Pong Game")
    pong_window.geometry("800x600")
    pong_window.configure(bg="black")
    canvas = tk.Canvas(pong_window, bg="black", width=800, height=600)
    canvas.pack()
    paddle_left = canvas.create_rectangle(50, 250, 70, 350, fill="white")
    paddle_right = canvas.create_rectangle(730, 250, 750, 350, fill="white")
    ball = canvas.create_oval(390, 290, 410, 310, fill="white")
    ball_dx = 5
    ball_dy = 5
    score_left = 0
    score_right = 0
    score_label = canvas.create_text(400, 50, text=f"{score_left} - {score_right}", font=("Arial", 24), fill="white")
    def move_paddle_left_up(event):
        canvas.move(paddle_left, 0, -20)
    def move_paddle_left_down(event):
        canvas.move(paddle_left, 0, 20)
    def move_paddle_right_up(event):
        canvas.move(paddle_right, 0, -20)
    def move_paddle_right_down(event):
        canvas.move(paddle_right, 0, 20)
    def update_game():
        nonlocal ball_dx, ball_dy, score_left, score_right
        canvas.move(ball, ball_dx, ball_dy)
        ball_pos = canvas.coords(ball)
        if ball_pos[1] <= 0 or ball_pos[3] >= 600:
            ball_dy *= -1
        if ball_pos[0] <= 0:
            score_right += 1
            reset_ball()
        elif ball_pos[2] >= 800:
            score_left += 1
            reset_ball()
        paddle_left_pos = canvas.coords(paddle_left)
        paddle_right_pos = canvas.coords(paddle_right)
        if (ball_pos[0] <= paddle_left_pos[2] and paddle_left_pos[1] < ball_pos[1] < paddle_left_pos[3]):
            ball_dx *= -1
        if (ball_pos[2] >= paddle_right_pos[0] and paddle_right_pos[1] < ball_pos[1] < paddle_right_pos[3]):
            ball_dx *= -1
        canvas.itemconfig(score_label, text=f"{score_left} - {score_right}")
        pong_window.after(16, update_game)
    def reset_ball():
        nonlocal ball_dx, ball_dy
        canvas.coords(ball, 390, 290, 410, 310)
        ball_dx = 5 * random.choice([-1, 1])
        ball_dy = 5 * random.choice([-1, 1])
    pong_window.bind("<w>", move_paddle_left_up)
    pong_window.bind("<s>", move_paddle_left_down)
    pong_window.bind("<Up>", move_paddle_right_up)
    pong_window.bind("<Down>", move_paddle_right_down)
    pong_window.focus_set()
    update_game()
btn_xo = tk.Button(
    root,
    text="Play XO",
    width=20,
    font=("Arial", 14),
    command=lambda: launch_game("XO", play_xo)
)
btn_xo.pack(pady=10)
btn_snake = tk.Button(
    root,
    text="Play Snake",
    width=20,
    font=("Arial", 14),
    command=lambda: launch_game("Snake", play_snake)
)
btn_snake.pack(pady=10)
btn_pong = tk.Button(
    root,
    text="Play Pong",
    width=20,
    font=("Arial", 14),
    command=lambda: launch_game("Pong", play_pong)
)
btn_pong.pack(pady=10)
root.mainloop()
