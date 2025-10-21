import tkinter as tk
import time

try:
    with open("labirint.txt", "r") as f:
        lines = f.readlines()
except FileNotFoundError:
    print("Файл 'labirint.txt' не найден")
    exit()

lines = [line.strip() for line in lines if line.strip()]

maze = []
for line in lines:
    row = [int(ch) for ch in line if ch in '01']
    if row:
        maze.append(row)

if not maze:
    print("Лабиринт пуст!")
    exit()

rows = len(maze)
cols = len(maze[0])

start = None
for r in range(1, rows - 1):
    for c in range(1, cols - 1):
        if maze[r][c] == 0:
            start = (r, c)
            break
    if start:
        break

exit_pos = None
boundary_zeros = []

for c in range(cols):
    if maze[0][c] == 0:
        boundary_zeros.append((0, c))
    if maze[rows - 1][c] == 0:
        boundary_zeros.append((rows - 1, c))

for r in range(rows):
    if maze[r][0] == 0:
        boundary_zeros.append((r, 0))
    if maze[r][cols - 1] == 0:
        boundary_zeros.append((r, cols - 1))

if len(boundary_zeros) == 1:
    exit_pos = boundary_zeros[0]
elif len(boundary_zeros) == 0:
    print("❌ Выход не найден! Должен быть ровно один 0 на границе.")
    exit()
else:
    print(f"⚠️ Найдено {len(boundary_zeros)} нулей на границе. Используется первый: {boundary_zeros[0]}")
    exit_pos = boundary_zeros[0]

if not start:
    print("❌ Старт не найден! Нужен хотя бы один 0 внутри лабиринта.")
    exit()

print(f"Старт: {start}, Выход: {exit_pos}")

root = tk.Tk()
root.title("Лабиринт")

cell_size = 50
canvas = tk.Canvas(root, width=cols * cell_size, height=rows * cell_size, bg="#e6e6e6")
canvas.pack()

def draw_maze():
    for r in range(rows):
        for c in range(cols):
            x1 = c * cell_size
            y1 = r * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            canvas.create_rectangle(x1, y1, x2, y2, fill="#f0f0f0", outline="#aaaaaa", width=1)
            if maze[r][c] == 1:
                canvas.create_rectangle(x1, y1, x2, y2, fill="#333333", outline="#555555", width=1)

roach_id = None

def draw_roach(r, c):
    global roach_id
    if roach_id:
        canvas.delete(roach_id)
    x1 = c * cell_size + cell_size // 3
    y1 = r * cell_size + cell_size // 3
    x2 = x1 + cell_size // 3
    y2 = y1 + cell_size // 3
    roach_id = canvas.create_oval(x1, y1, x2, y2, fill="orange", outline="black", width=2)

def draw_exit(r, c):
    x1 = c * cell_size + cell_size // 4
    y1 = r * cell_size + cell_size // 4
    x2 = x1 + cell_size // 2
    y2 = y1 + cell_size // 2
    canvas.create_rectangle(x1, y1, x2, y2, fill="#9370DB", outline="purple", width=2)

def draw_dot(r, c):
    x1 = c * cell_size + cell_size // 2 - 3
    y1 = r * cell_size + cell_size // 2 - 3
    x2 = x1 + 6
    y2 = y1 + 6
    canvas.create_oval(x1, y1, x2, y2, fill="#7FFFD4", outline="")
visited = set()
path = []

def dfs(r, c):
    if (r, c) == exit_pos:
        draw_roach(r, c)
        root.update()
        time.sleep(0.5)  
        return True

    visited.add((r, c))
    draw_roach(r, c)
    root.update()
    time.sleep(0.2)

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            if maze[nr][nc] == 0 and (nr, nc) not in visited:
                path.append((nr, nc))
                if dfs(nr, nc):
                    return True
                path.pop()

    return False

draw_maze()
draw_exit(exit_pos[0], exit_pos[1])
draw_roach(start[0], start[1])
root.update()

if dfs(start[0], start[1]):
    for step in path:
        if step != exit_pos and step != start:
            draw_dot(step[0], step[1])
    print("🎉 Таракан выбрался! Путь отмечен мятыми точками.")
else:
    print("❌ Выход не найден.")

root.mainloop()