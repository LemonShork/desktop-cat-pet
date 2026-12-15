import tkinter as tk
import os
import ctypes
from ctypes import wintypes
import random

messages = ["Meow!", "Purr!", "Nya!", "Mrrreow!", ":3"]

class RECT(ctypes.Structure):
    _fields_ = [("left", wintypes.LONG), ("top", wintypes.LONG),
                ("right", wintypes.LONG), ("bottom", wintypes.LONG)]


def work_area():
    rect = RECT()
    ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(rect), 0)
    return rect


HERE = os.path.dirname(os.path.abspath(__file__))

window = tk.Tk()

window.title("Kitty")
window.bind("<Button-3>", lambda e: window.destroy())
window.overrideredirect(True)
window.attributes("-topmost", True)
window.attributes("-transparentcolor", "magenta")
window.config(bg="magenta")

img = tk.PhotoImage(file=os.path.join(HERE, "assets", "cat.png"))
label = tk.Label(window, image=img, bg="magenta", borderwidth=0)
label.pack()

SPEED_X = 300
SPEED_Y = 180
FRAME_MS = 16
bubble = None

pos = 4.0
y = 300.0
stepy = SPEED_Y * FRAME_MS / 1000
stepx = SPEED_X * FRAME_MS / 1000

area = work_area()
BOTTOM = area.bottom
print("work area bottom:", BOTTOM)

def on_click(event):
    global stepx, bubble
    stepx = -stepx
    print("Meow!")
    
    if bubble is not None and bubble.winfo_exists():
        bubble.destroy()

    msg = random.choice(messages)
    print(msg)
    
    bubble = tk.Toplevel(window)
    tk.Label(bubble, text=(msg), bg="pink", padx=6, pady=2).pack()
    bubble.attributes("-topmost", True)
    bubble.overrideredirect(True)
    bubble.geometry(f"+{int(pos)}+{int(y - 30)}")
    bubble.after(2000, bubble.destroy)
    

window.bind("<Button-1>", on_click)


def tick():
    global pos, stepx, y, stepy, bubble
    pos = pos + stepx
    y = y + stepy
    
    if y <= 0:
        y = 0
        stepy = -stepy
        
    elif y + img.height() >= BOTTOM:
        y = BOTTOM - img.height()
        stepy = -stepy
        
    if pos <= 0:
        pos = 0
        stepx = -stepx
        
    elif pos + img.width() >= window.winfo_screenwidth():
        pos = window.winfo_screenwidth() - img.width()
        stepx = -stepx
    window.geometry(f"+{int(pos)}+{int(y)}")
    window.after(FRAME_MS, tick)
    
    if bubble is not None and bubble.winfo_exists():
        bubble.geometry(f"+{int(pos)}+{int(y - 30)}")


tick()
window.mainloop()
