import tkinter as tk
from math import sqrt

# Function to update expression
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

# Evaluate expression
def equalpress():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except:
        equation.set("Error")
        expression = ""

# Clear screen
def clear():
    global expression
    expression = ""
    equation.set("")

# Square root
def square_root():
    global expression
    try:
        result = sqrt(float(expression))
        equation.set(result)
        expression = str(result)
    except:
        equation.set("Error")
        expression = ""

# Main window
gui = tk.Tk()
gui.title("Advanced Calculator")
gui.geometry("420x600")
gui.configure(bg="#1e1e1e")

expression = ""
equation = tk.StringVar()

entry = tk.Entry(
    gui,
    textvariable=equation,
    font=("Arial", 24),
    bg="white",
    bd=10,
    justify="right"
)

entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20)

# Buttons
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('%',4,2), ('+',4,3),
]

for (text,row,col) in buttons:
    tk.Button(
        gui,
        text=text,
        font=("Arial",18),
        width=6,
        height=2,
        bg="#2d2d2d",
        fg="white",
        command=lambda t=text: press(t)
    ).grid(row=row,column=col,padx=5,pady=5)

# Extra buttons
tk.Button(
    gui,text="C",
    font=("Arial",18),
    width=6,height=2,
    bg="red",fg="white",
    command=clear
).grid(row=5,column=0,padx=5,pady=5)

tk.Button(
    gui,text="√",
    font=("Arial",18),
    width=6,height=2,
    bg="green",fg="white",
    command=square_root
).grid(row=5,column=1,padx=5,pady=5)

tk.Button(
    gui,text="^",
    font=("Arial",18),
    width=6,height=2,
    bg="orange",
    command=lambda: press("**")
).grid(row=5,column=2,padx=5,pady=5)

tk.Button(
    gui,text="=",
    font=("Arial",18),
    width=6,height=2,
    bg="blue",fg="white",
    command=equalpress
).grid(row=5,column=3,padx=5,pady=5)

gui.mainloop()