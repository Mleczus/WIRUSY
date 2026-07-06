import tkinter as tk
import random
import time
import threading
import winsound
import tkinter.font as tkFont
from PIL import Image, ImageTk
import subprocess
import os
import sys
import winsound

def resource_path(filename):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath("")
    return os.path.join(base_path, filename)

# =====================
# CONFIG
# =====================

COLORS = ["red", "green", "blue", "purple", "cyan", "yellow", "orange", "pink"]
FONTS = ["Arial", "Comic Sans MS", "Courier New", "Impact", "Verdana"]

MAX_WINDOWS = 9999
WINDOW_INTERVAL = 100

# CMD SETTINGS
MAX_CMD = 9999
running = False
start_time = time.time()

windows = []

cmd_running = False
cmd_count = 0

# =====================
# SOUND
# =====================

def play_sound():
    try:
        sound_path = resource_path("sound.wav")

        winsound.PlaySound(
            sound_path,
            winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP
        )
    except:
        pass
# =====================
# GUI
# =====================

root = tk.Tk()
root.title("YOU ARE AN IDIOT!!!")
root.geometry("800x500")

canvas = tk.Canvas(root, highlightthickness=6, bg="black")
canvas.pack(fill="both", expand=True)

# =====================
# LOGO
# =====================

try:
    img = Image.open(resource_path("logo.jpg")).resize((150, 150))
    logo = ImageTk.PhotoImage(img)
    canvas.create_image(400, 250, image=logo)
except:
    logo = None

# =====================
# TEXT
# =====================

main_text = canvas.create_text(
    400, 120,
    text="YOU ARE AN IDIOT!!!",
    fill="red",
    font=("Arial", 30, "bold")
)

timer_text = canvas.create_text(
    700, 30,
    text="0s",
    fill="red",
    font=("Arial", 14)
)

# =====================
# EFFECTS
# =====================

def bg_colors():
    if not running:
        return
    canvas.config(bg=random.choice(COLORS))
    root.after(300, bg_colors)

def glitch_text():
    if not running:
        return

    canvas.itemconfig(
        main_text,
        fill=random.choice(COLORS),
        font=(random.choice(FONTS), random.randint(20, 50), "bold")
    )

    x = 400 + random.randint(-10, 10)
    y = 120 + random.randint(-10, 10)
    canvas.coords(main_text, x, y)

    root.after(150, glitch_text)

def timer_update():
    if not running:
        return

    elapsed = int(time.time() - start_time)
    canvas.itemconfig(timer_text, text=f"{elapsed}s")
    root.after(300, timer_update)

def border_glitch():
    if not running:
        return

    canvas.config(highlightbackground=random.choice(COLORS))
    root.after(200, border_glitch)

# =====================
# POPUP WINDOWS
# =====================

def spawn_windows():
    if not running:
        return

    if len(windows) < MAX_WINDOWS:
        w = tk.Toplevel(root)
        w.title("YOU ARE AN IDIOT!!!")
        w.geometry("300x150")
        w.configure(bg="black")

        tk.Label(
            w,
            text="YOU ARE AN IDIOT!!!",
            fg="red",
            bg="black",
            font=("Arial", 14, "bold")
        ).pack(expand=True)

        windows.append(w)

    root.after(WINDOW_INTERVAL, spawn_windows)

# =====================
# CMD (MAX 3 OKNA)
# =====================

def cmd_flicker():
    global cmd_count

    if not running:
        return

    if cmd_running and cmd_count < MAX_CMD:
        subprocess.Popen(
            "cmd.exe /c echo YOU ARE AN IDIOT!!! & timeout /t 2",
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )

        cmd_count += 2
        root.after(300, cmd_flicker)

# =====================
# START / STOP
# =====================

def start():
    global running, start_time, cmd_running, cmd_count

    if running:
        return

    running = True
    start_time = time.time()

    cmd_running = True
    cmd_count = 0

    threading.Thread(target=play_sound, daemon=True).start()

    bg_colors()
    glitch_text()
    timer_update()
    border_glitch()
    spawn_windows()
    cmd_flicker()

def stop():
    global running, cmd_running, cmd_count

    running = False
    cmd_running = False
    cmd_count = 0

    winsound.PlaySound(None, winsound.SND_PURGE)

    for w in windows:
        try:
            w.destroy()
        except:
            pass

    windows.clear()

# =====================
# BUTTONS
# =====================

tk.Button(root, text="START", command=start).pack()
tk.Button(root, text="STOP", command=stop).pack()

root.mainloop()