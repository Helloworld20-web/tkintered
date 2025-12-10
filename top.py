# Import necessary libraries
from tkinter import *

# Setting up Main Window
root = Tk()
root.geometry("400x300")
root.title("main")

# Function to open New (Top Level) Window
def topwin():
    # Setting up Top Window
    top = Toplevel()
    top.geometry("360x140")
    top.title("Top Level 1")
    # Adding a label widget to Top Window
    l2 = Label(top, text = "This is toplevel window")
    l2.pack()

    top.mainloop()

def top2win():
    # Setting up Top Window
    top = Toplevel()
    top.geometry("360x120")
    top.title("Top Level 2")
    # Adding a label widget to Top Window
    l2 = Label(top, text = "This is another toplevel window")
    l2.pack()

    top.mainloop()


# Adding a label and button Widget to Root (Main) Window
l = Label(root, text = "This is root window")
btn = Button(root, text = "click here to open a first window", command = topwin)
btn2 = Button(root, text = "click here to open a second window", command = top2win)

# Arranging widgets
l.pack()
btn.pack()
btn2.pack()

root.mainloop()