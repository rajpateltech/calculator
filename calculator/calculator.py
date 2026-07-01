import tkinter as tk

# ---------------- Window ----------------
root = tk.Tk()
root.title("Modern Calculator")
root.geometry("360x550")
root.configure(bg="#1E1E1E")
root.resizable(False, False)

expression = ""

# ---------------- Functions ----------------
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

def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

# ---------------- Display ----------------
equation = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=equation,
    font=("Segoe UI", 28),
    bd=0,
    bg="#252526",
    fg="white",
    justify="right"
)

display.pack(fill="both", ipadx=8, ipady=25, padx=15, pady=20)

# ---------------- Buttons ----------------
buttons = [
    ["AC", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "=",]
]

frame = tk.Frame(root, bg="#1E1E1E")
frame.pack(expand=True, fill="both", padx=10)

for row in buttons:
    row_frame = tk.Frame(frame, bg="#1E1E1E")
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            command = equal
            color = "#FF9500"
        elif btn == "AC":
            command = clear
            color = "#D32F2F"
        elif btn == "⌫":
            command = backspace
            color = "#616161"
        else:
            command = lambda x=btn: press(x)
            color = "#3A3A3A"

        button = tk.Button(
            row_frame,
            text=btn,
            command=command,
            font=("Segoe UI", 18, "bold"),
            bg=color,
            fg="white",
            bd=0,
            activebackground="#505050",
            activeforeground="white"
        )

        button.pack(side="left", expand=True, fill="both", padx=5, pady=5)

root.mainloop()