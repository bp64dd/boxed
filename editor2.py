from fileinput import filename
import tkinter as tk
from tkinter import messagebox as msb
from tkinter import filedialog as fd

TILE_SIZE = 32
GRID_WIDTH = 25
GRID_HEIGHT = 18
APP_TITLE = "Boxed Level Editor 2"

root = tk.Tk()
root.geometry("800x670")
root.title(APP_TITLE + " - <new>")
root.resizable(False, False)
root.iconbitmap("sprites/icon-editor.ico")

MAP = ["WWWWWWWWWWWWWWWWWWWWWWWWW",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W--------P--------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------E",
       "W-----------------------W",
       "W-----------------------W",
       "W-----------------------W",
       "WWWWWWWWWWWWWWWWWWWWWWWWW"]
NEW_MAP = [row[:] for row in MAP]

WALL_SPRITE = tk.PhotoImage(file="sprites/wall.png")
LOCK_SPRITE = tk.PhotoImage(file="sprites/lock.png")
BOX_SPRITE = tk.PhotoImage(file="sprites/box.png")
SPIKEBALL_SPRITE = tk.PhotoImage(file="sprites/spikeball.png")
EXIT_SPRITE = tk.PhotoImage(file="sprites/exit.png")
P_DOWN_SPRITE = tk.PhotoImage(file="sprites/pidledown.png")
POINT_SPRITE = tk.PhotoImage(file="sprites/point.png")
ROBOT_DOWN_SPRITE = tk.PhotoImage(file="sprites/robotdown.png")
ERASER_SPRITE = tk.PhotoImage(file="sprites/eraser.png")

TILES = ["W", "G", "K", "S", "E", "P", "O", "R", "-"]
TILE_ICONS = [WALL_SPRITE, LOCK_SPRITE, BOX_SPRITE, SPIKEBALL_SPRITE, EXIT_SPRITE, P_DOWN_SPRITE, POINT_SPRITE, ROBOT_DOWN_SPRITE, ERASER_SPRITE]
TILE_NAMES = ["Wall", "Lock", "Box", "Spikeball", "Exit", "Player", "Point peg", "Robot", "Eraser"]
current_tile = 0

def load_level():
    global MAP
    filename = fd.askopenfilename(title="Load level...", filetypes=[("Text files", "*.txt")])
    try:
        with open(filename, "r") as f:
            MAP = [line.strip() for line in f.readlines()]
            redraw()
            root.title(APP_TITLE + " - " + filename)
    except Exception as e:
        msb.showerror("Pay attention!", f"Cannot open this level. '{e}'")

def save_level():
    if check_map_validity():
        filename = fd.asksaveasfilename(title="Save level...", defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        try:
            with open(filename, "w") as f:
                for line in MAP:
                    f.write(line + "\n")
                root.title(APP_TITLE + " - " + filename)
        except Exception as e:
            msb.showerror("Pay attention!", f"Cannot save this level. '{e}'")

def new_level():
    global MAP
    a = msb.askyesnocancel("Pay attention!", "Do you want to save this level before creating a new one?")
    if a is True:
        if check_map_validity():
            save_level()
    elif a is False:
        MAP = NEW_MAP.copy()
        redraw()
    if a is True or a is False:
        root.title(APP_TITLE + " - <new>")

def screen_coords(x, y):
    return (x * TILE_SIZE, y * TILE_SIZE)

def redraw():
    canvas.delete("all")
    create_level_grid(canvas)
    draw_level()

def draw_level():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            tile = MAP[y][x]
            if tile == "W":
                canvas.create_image(screen_coords(x, y), image=WALL_SPRITE, anchor="nw")
            elif tile == "G":
                canvas.create_image(screen_coords(x, y), image=LOCK_SPRITE, anchor="nw")
            elif tile == "S":
                canvas.create_image(screen_coords(x, y), image=SPIKEBALL_SPRITE, anchor="nw")
            elif tile == "E":
                canvas.create_image(screen_coords(x, y), image=EXIT_SPRITE, anchor="nw")
            elif tile == "K":
                canvas.create_image(screen_coords(x, y), image=BOX_SPRITE, anchor="nw")
            elif tile == "P":
                canvas.create_image(screen_coords(x, y), image=P_DOWN_SPRITE, anchor="nw")
            elif tile == "O":
                canvas.create_image(screen_coords(x, y), image=POINT_SPRITE, anchor="nw")
            elif tile == "R":
                canvas.create_image(screen_coords(x, y), image=ROBOT_DOWN_SPRITE, anchor="nw")

def create_level_grid(canvas):
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            canvas.create_rectangle(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, outline="grey")

def draw_tile(event):
    mouse_x, mouse_y = event.x, event.y
    grid_x = mouse_x // TILE_SIZE
    grid_y = mouse_y // TILE_SIZE
    if 0 <= grid_x < GRID_WIDTH and 0 <= grid_y < GRID_HEIGHT:
        MAP[grid_y] = MAP[grid_y][:grid_x] + TILES[current_tile] + MAP[grid_y][grid_x + 1:]
        redraw()

def set_current_tile(tile_index):
    global current_tile, tile_image
    current_tile = tile_index
    tile_label.config(text="Current tile: " + TILE_NAMES[current_tile])
    tile_image.config(image=TILE_ICONS[current_tile])

def check_map_validity():
    player_count = sum(row.count("P") for row in MAP)
    exit_count = sum(row.count("E") for row in MAP)
    if player_count != 1:
        msb.showerror("Pay attention!", "There must be exactly one player on the map.")
        return False
    if exit_count != 1:
        msb.showerror("Pay attention!", "There must be exactly one exit on the map.")
        return False
    return True

def ask_quit():
    a = msb.askyesnocancel("Pay attention!", "Do you want to save this level before quitting?")
    if a is True:
        if check_map_validity():
            save_level()
            root.destroy()
    elif a is False:
        root.destroy()

def about():
    msb.showinfo("About", "Boxed Level Editor 2\nBy Banana Pudding 64\nVersion 1.0 (2/Dec/2026)")

menubar = tk.Menu(root)
root.config(menu=menubar)

file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New", command=new_level, accelerator="Ctrl+N")
file_menu.add_separator()
file_menu.add_command(label="Save level", command=save_level, accelerator="Ctrl+S")
file_menu.add_command(label="Load level", command=load_level, accelerator="Ctrl+O")
file_menu.add_separator()
file_menu.add_command(label="Quit", command=ask_quit, accelerator="Alt+F4")

tile_menu = tk.Menu(menubar, tearoff=0)
tile_menu.add_command(label="Player", command=lambda: set_current_tile(5), image=P_DOWN_SPRITE, compound="left")
tile_menu.add_command(label="Wall", command=lambda: set_current_tile(0), image=WALL_SPRITE, compound="left")
tile_menu.add_command(label="Lock", command=lambda: set_current_tile(1), image=LOCK_SPRITE, compound="left")
tile_menu.add_command(label="Box", command=lambda: set_current_tile(2), image=BOX_SPRITE, compound="left")
tile_menu.add_command(label="Spikeball", command=lambda: set_current_tile(3), image=SPIKEBALL_SPRITE, compound="left")
tile_menu.add_command(label="Exit", command=lambda: set_current_tile(4), image=EXIT_SPRITE, compound="left")
tile_menu.add_command(label="Point Peg", command=lambda: set_current_tile(6), image=POINT_SPRITE, compound="left")
tile_menu.add_command(label="Robot", command=lambda: set_current_tile(7), image=ROBOT_DOWN_SPRITE, compound="left")
tile_menu.add_separator()
tile_menu.add_command(label="Eraser", command=lambda: set_current_tile(8), image=ERASER_SPRITE, compound="left")

help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(label="Contents")
help_menu.add_separator()
help_menu.add_command(label="About...", command=about)

menubar.add_cascade(label="File", menu=file_menu)
menubar.add_cascade(label="Tile Palette", menu=tile_menu)
menubar.add_cascade(label="Help", menu=help_menu)

canvas = tk.Canvas(root, background="white", width=800, height=600)
canvas.bind("<Button-1>", draw_tile)
canvas.pack()
create_level_grid(canvas)
draw_level()

tile_status = tk.Frame(root)
tile_status.pack()

tile_label = tk.Label(tile_status, text="Current tile: " + TILE_NAMES[current_tile])
tile_label.pack(side=tk.LEFT)

tile_image = tk.Label(tile_status, image=TILE_ICONS[current_tile])
tile_image.pack(side=tk.LEFT, padx=10)

root.protocol("WM_DELETE_WINDOW", ask_quit)
root.mainloop()