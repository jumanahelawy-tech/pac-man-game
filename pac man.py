import tkinter as tk
import random

CELL = 40
ROWS = 10
COLS = 12

WIDTH = COLS * CELL
HEIGHT = ROWS * CELL

root = tk.Tk()
root.title("Smart AI Pac-Man")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black"
)
canvas.pack()

# المتاهة
maze = [
[1,1,1,1,1,1,1,1,1,1,1,1],
[1,0,0,0,0,0,0,0,0,0,0,1],
[1,0,1,1,0,1,1,1,0,1,0,1],
[1,0,0,0,0,0,0,1,0,1,0,1],
[1,0,1,1,1,0,0,0,0,0,0,1],
[1,0,0,0,1,0,1,1,1,1,0,1],
[1,0,1,0,0,0,0,0,0,1,0,1],
[1,0,1,1,1,1,0,1,0,0,0,1],
[1,0,0,0,0,0,0,1,0,0,0,1],
[1,1,1,1,1,1,1,1,1,1,1,1]
]

# النقاط
dots = []
for r in range(ROWS):
    for c in range(COLS):
        if maze[r][c] == 0:
            dots.append((r, c))

# pacman
pacman = [1, 1]
visited = set()
direction = "right"

# ghosts
ghosts = [
    [8, 10],
    [1, 10]
]

score = 0

score_text = canvas.create_text(
    70, 20,
    text="Score: 0",
    fill="white",
    font=("Arial", 14)
)


def draw_game():

    canvas.delete("game")

    # walls
    for r in range(ROWS):
        for c in range(COLS):

            x1 = c * CELL
            y1 = r * CELL

            if maze[r][c] == 1:
                canvas.create_rectangle(
                    x1, y1,
                    x1+CELL, y1+CELL,
                    fill="blue",
                    tags="game"
                )

    # dots
    for r, c in dots:

        x = c*CELL + CELL//2
        y = r*CELL + CELL//2

        canvas.create_oval(
            x-4, y-4,
            x+4, y+4,
            fill="white",
            tags="game"
        )

    # ghosts
    for gr, gc in ghosts:

        x = gc*CELL
        y = gr*CELL

        canvas.create_oval(
            x+5, y+5,
            x+35, y+35,
            fill="red",
            tags="game"
        )

    # pacman direction
    angles = {
        "right": (30, 300),
        "left": (210, 300),
        "up": (120, 300),
        "down": (300, 300)
    }

    start, extent = angles[direction]

    pr, pc = pacman

    x = pc*CELL
    y = pr*CELL

    canvas.create_arc(
        x+5, y+5,
        x+35, y+35,
        start=start,
        extent=extent,
        fill="yellow",
        outline="yellow",
        tags="game"
    )


def possible_moves(pos):

    r, c = pos

    moves = []

    dirs = [
        (-1,0,"up"),
        (1,0,"down"),
        (0,-1,"left"),
        (0,1,"right")
    ]

    for dr, dc, name in dirs:

        nr = r + dr
        nc = c + dc

        if maze[nr][nc] == 0:
            moves.append((nr, nc, name))

    return moves


def move_ghosts():

    for ghost in ghosts:

        moves = possible_moves(ghost)

        new_move = random.choice(moves)

        ghost[0] = new_move[0]
        ghost[1] = new_move[1]


def ai_move():

    global score, direction

    current = tuple(pacman)

    visited.add(current)

    moves = possible_moves(pacman)

    # الأماكن الجديدة أولًا
    new_places = []

    for move in moves:
        place = (move[0], move[1])

        if place not in visited:
            new_places.append(move)

    if new_places:
        chosen = random.choice(new_places)
    else:
        chosen = random.choice(moves)

    pacman[0] = chosen[0]
    pacman[1] = chosen[1]
    direction = chosen[2]

    # أكل النقطة
    if tuple(pacman) in dots:

        dots.remove(tuple(pacman))

        score += 1

        canvas.itemconfig(
            score_text,
            text="Score: " + str(score)
        )

    # الأشباح تتحرك
    move_ghosts()

    # collision
    for ghost in ghosts:

        if pacman[0] == ghost[0] and pacman[1] == ghost[1]:

            draw_game()

            canvas.create_text(
                WIDTH//2,
                HEIGHT//2,
                text="GAME OVER",
                fill="red",
                font=("Arial", 24)
            )

            return

    draw_game()

    if dots:
        root.after(300, ai_move)


draw_game()
ai_move()

root.mainloop()