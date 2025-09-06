import tkinter as tk
from calculator import add, subtract, multiply, divide, percentage, square, square_root, power, negate, sin, cos, tan
from tkinter import font

# Initialize window
root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("550x700")
root.resizable(False, False)

# Display Entry
entry = tk.Entry(root, width=23, font=('arial',23), borderwidth=3, relief='ridge', justify='right')
entry.grid(row=0, column=0, columnspan=4, pady=20, padx=10)

default_fg = '#000'

# Entry input functions
def click(char):
    entry.config(fg=default_fg)
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + char)

def clear():
    entry.config(fg=default_fg)
    entry.delete(0, tk.END)

def calculate():
    try:
        expr = entry.get()
        expr = expr.replace('^', '**')
        result = eval(expr)
        if isinstance(result, float):
            result = round(result, 6)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

# Special functions
def press_percentage():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(percentage(val)))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

def press_square():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(square(val)))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

def press_sqrt():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(square_root(val)))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

def press_negate():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(negate(val)))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

def press_sin():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(round(sin(val),6)))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

def press_cos():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(round(cos(val),6)))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

def press_tan():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(round(tan(val),6)))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        entry.config(fg='red')

# Button colors
num_bg = "#f0f0f0"
op_bg = "#d9d9d9"
adv_bg = "#add8e6"
trig_bg = "#90ee90"
equal_bg = "#32cd32"

# Button layout
button_config = [
    # Trigonometric functions row
    ('sin', press_sin, trig_bg), ('cos', press_cos, trig_bg), ('tan', press_tan, trig_bg), ('AC', clear, op_bg),
    # Advanced functions row
    ('+/-', press_negate, adv_bg), ('%', press_percentage, adv_bg), ('√', press_sqrt, adv_bg), ('x²', press_square, adv_bg),
    # Numbers and operators
    ('7', lambda: click('7'), num_bg), ('8', lambda: click('8'), num_bg), ('9', lambda: click('9'), num_bg), ('/', lambda: click('/'), op_bg),
    ('4', lambda: click('4'), num_bg), ('5', lambda: click('5'), num_bg), ('6', lambda: click('6'), num_bg), ('*', lambda: click('*'), op_bg),
    ('1', lambda: click('1'), num_bg), ('2', lambda: click('2'), num_bg), ('3', lambda: click('3'), num_bg), ('-', lambda: click('-'), op_bg),
    ('0', lambda: click('0'), num_bg), ('.', lambda: click('.'), num_bg), ('^', lambda: click('^'), adv_bg), ('+', lambda: click('+'), op_bg),
    # Equal button
    ('=', calculate, equal_bg)
]

# Place buttons in grid
row = 1
col = 0
for (text, func, color) in button_config:
    width = 8 if text != '=' else 35
    height = 2
    btn = tk.Button(root, text=text, width=width, height=height, font=('arial',18),
                    bg=color, fg='#000', command=func)
    btn.grid(row=row, column=col, padx=5, pady=5, columnspan=1 if text != '=' else 4)
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()