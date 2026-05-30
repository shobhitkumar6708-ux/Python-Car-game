import tkinter as tk
from math import *

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Advanced Scientific Calculator")
root.geometry("600x750")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

expression = ""
equation = tk.StringVar()

# ---------------- FUNCTIONS ----------------

def press(value):
    global expression
    expression += str(value)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)

def calculate():
    global expression

    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result

    except:
        equation.set("Error")
        expression = ""

# ---------------- KEYBOARD SUPPORT ----------------

def key_press(event):
    global expression

    key = event.keysym

    if key in "0123456789":
        press(key)

    elif key == "plus":
        press("+")

    elif key == "minus":
        press("-")

    elif key == "asterisk":
        press("*")

    elif key == "slash":
        press("/")

    elif key == "period":
        press(".")

    elif key == "Return":
        calculate()

    elif key == "BackSpace":
        backspace()

root.bind("<Key>", key_press)

# ---------------- DISPLAY ----------------

entry = tk.Entry(
    root,
    textvariable=equation,
    font=("Consolas", 24),
    justify="right",
    bd=10,
    bg="white"
)

entry.grid(
    row=0,
    column=0,
    columnspan=5,
    padx=10,
    pady=15,
    ipadx=10,
    ipady=20
)

# ---------------- BUTTON STYLE ----------------

btn = {
    "font": ("Arial", 16),
    "width": 6,
    "height": 2
}

# ---------------- ROW 1 ----------------

tk.Button(root,text="sin",command=lambda: press("sin("),**btn).grid(row=1,column=0)
tk.Button(root,text="cos",command=lambda: press("cos("),**btn).grid(row=1,column=1)
tk.Button(root,text="tan",command=lambda: press("tan("),**btn).grid(row=1,column=2)
tk.Button(root,text="√",command=lambda: press("sqrt("),**btn).grid(row=1,column=3)
tk.Button(root,text="C",bg="red",fg="white",command=clear,**btn).grid(row=1,column=4)

# ---------------- ROW 2 ----------------

tk.Button(root,text="log",command=lambda: press("log10("),**btn).grid(row=2,column=0)
tk.Button(root,text="ln",command=lambda: press("log("),**btn).grid(row=2,column=1)
tk.Button(root,text="π",command=lambda: press("pi"),**btn).grid(row=2,column=2)
tk.Button(root,text="e",command=lambda: press("e"),**btn).grid(row=2,column=3)
tk.Button(root,text="⌫",bg="orange",command=backspace,**btn).grid(row=2,column=4)

# ---------------- ROW 3 ----------------

for i, val in enumerate(["7","8","9","/","%"]):
    tk.Button(root,text=val,command=lambda v=val: press(v),**btn).grid(row=3,column=i)

# ---------------- ROW 4 ----------------

for i, val in enumerate(["4","5","6","*","("]):
    tk.Button(root,text=val,command=lambda v=val: press(v),**btn).grid(row=4,column=i)

# ---------------- ROW 5 ----------------

for i, val in enumerate(["1","2","3","-",")"]):
    tk.Button(root,text=val,command=lambda v=val: press(v),**btn).grid(row=5,column=i)

# ---------------- ROW 6 ----------------

for i, val in enumerate(["0",".","+","**2"]):
    tk.Button(root,text=val,command=lambda v=val: press(v),**btn).grid(row=6,column=i)

tk.Button(
    root,
    text="=",
    bg="green",
    fg="white",
    command=calculate,
    **btn
).grid(row=6,column=4)

# ---------------- INFO ----------------

info = tk.Label(
    root,
    text="Keyboard: Enter = Calculate | Backspace = Delete",
    bg="#1e1e1e",
    fg="white",
    font=("Arial",12)
)

info.grid(row=7,column=0,columnspan=5,pady=15)

root.mainloop()