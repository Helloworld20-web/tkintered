from tkinter import *
from tkinter import messagebox

# Function to evaluate the expression
def press(key):
    entry_text.set(entry_text.get() + str(key))

def clear():
    entry_text.set("")

def backspace():
    current_text = entry_text.get()
    entry_text.set(current_text[:-1])

def evaluate():
    try:
        result = str(eval(entry_text.get()))
        entry_text.set(result)
    except:
        messagebox.showerror("Error", "Invalid Expression")

# Create main window
window = Tk()
window.title("Calculator")
window.geometry("550x650")
window.config(bg="grey")
window.resizable(False, False)

# Entry widget
entry_text = StringVar()
entry = Entry(window, textvariable=entry_text, font=("Arial", 20), bd=10, relief="ridge", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, pady=10)

# Button Frame
frame = Frame(window, bg="grey")
frame.pack()

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        btn = Button(frame, text=text, width=5, height=2, font=("Arial", 18),
                        command=evaluate, bg="green")
    else:
        btn = Button(frame, text=text, bg="grey", width=5, height=2, font=("Arial", 18),
                        command=lambda key=text: press(key))
    btn.grid(row=row, column=col, padx=5, pady=5)

# Extra Buttons
Button(frame, text="AC", width=5, height=2, font=("Arial", 18), command=clear, bg="green").grid(row=5, column=0, padx=5, pady=5)
Button(frame, text="DEL", width=5, height=2, font=("Arial", 18), command=backspace, bg="green").grid(row=5, column=1, padx=5, pady=5)

window.mainloop()
