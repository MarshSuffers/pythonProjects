from tkinter import *
from tkinter.font import BOLD
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = ""

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    global timer, reps

    if timer:
        window.after_cancel(timer)
        timer = ""
    
    title.config(text="Timer", fg=GREEN)
    canvas.itemconfig(timer_text, text="00:00")
    checks.config(text="")
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global reps
    reps += 1

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        title.config(text="Break", fg=RED)
        countdown(long_break_sec)
    elif reps % 2 == 0:
        title.config(text="Break", fg=PINK)
        countdown(short_break_sec)
    else:
        title.config(text="Work", fg=GREEN)
        countdown(work_sec)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 

def countdown(count):

    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, countdown, count -1)
    else:
        marks = ""
        for _ in range(math.floor(reps/2)):
            marks += "✓"
        checks.config(text=marks)
        start_timer()

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Podomoro")
window.config(padx=100, pady=50, bg=YELLOW)

title = Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 50))
title.grid(row=0, column=1)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, BOLD))
canvas.grid(row=1, column=1)

ssButton = Button(text="Start", highlightthickness=0, bg=YELLOW, fg=GREEN, command=start_timer)
ssButton.grid(row=2, column=0)
resetButton = Button(text="Reset", highlightthickness=0, bg=YELLOW, fg=GREEN, command=reset_timer)
resetButton.grid(row=2, column=2)

checks = Label(fg=GREEN, bg=YELLOW)
checks.grid(row=3, column=1)

window.mainloop()
