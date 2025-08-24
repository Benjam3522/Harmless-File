import tkinter as tk
import random

root = tk.Tk()
root.title("SYSTEM ERROR")
root.attributes("-fullscreen", True)
root.configure(bg="black")

glitch_messages = [
    "ERROR: System Failure Detected",
    "CRITICAL ERROR: System Malfunction",
    "WARNING: Unauthorized Access Attempt",
    "SYSTEM CRASH IMMINENT",
    "FATAL ERROR: Disk Corruption Detected"
]

labels = []
for _ in range(30):
    lbl = tk.Label(root, text=random.choice(glitch_messages), fg="red", bg="black", font=("Courier", 20, "bold"))
    lbl.place(x=random.randint(0, root.winfo_screenwidth()-200), y=random.randint(0, root.winfo_screenheight()-50))
    labels.append(lbl)

def flicker(count=[0]):
    for lbl in labels:
        lbl.config(fg=random.choice(["red", "white", "blue", "yellow", ]))
        lbl.place(x=random.randint(0, root.winfo_screenwidth()-200), y=random.randint(0, root.winfo_screenheight()-50))
    count[0] += 1
    if count[0] < 50:
        root.after(100, flicker, count)
    else:
        show_bsod()

def show_bsod():
    for lbl in labels:
        lbl.destroy()
    root.configure(bg="#0000AA")

    bsod_text = """
A problem has been detected and Windows has been shut down to prevent damage to your computer.

The problem seems to be caused by the following file: harmless_app.exe

If this is the first time you've seen this Stop error screen, restart your computer. If this screen appears again, follow these steps:

Check to make sure any new hardware or software is properly installed. If this is a new installation, ask your hardware or software manufacturer for any Windows updates you might need.


Technical Information:

*** STOP: 0x0000007B (0xF78D2524, 0xC0000034, 0x00000000, 0x00000000)
"""
    global bsod_label
    bsod_label = tk.Label(root, text=bsod_text, fg="white", bg="#0000AA", font=("Consolas", 16), justify="left")
    bsod_label.place(x=50, y=50)

    global glitch_overlays
    glitch_overlays = []
    for _ in range(15):
        gl = tk.Label(root, text=random.choice(glitch_messages), fg=random.choice(["white", "red", "green", "yellow"]), bg="#0000AA", font=("Courier", random.randint(12, 22), "bold"))
        gl.place(x=random.randint(0, root.winfo_screenwidth()-200), y=random.randint(0, root.winfo_screenheight()-50))
        glitch_overlays.append(gl)
        
    shake_and_flicker()

def shake_and_flicker():
    x = random.randint(45, 55)
    y = random.randint(45, 55)
    bsod_label.place(x=x, y=y)
    root.after(50, shake_and_flicker)

    for gl in glitch_overlays:
        gl.config(fg=random.choice(["white", "red", "green", "yellow"]))
        gl.place(x=random.randint(0, root.winfo_screenwidth()-200), y=random.randint(0, root.winfo_screenheight()-50))
        delay = random.randint(50, 200)
        root.after(delay, glitch_overlays, gl)
        
flicker()
root.mainloop()