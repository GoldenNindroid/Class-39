from tkinter import *
from tkinter import messagebox

win = Tk()
win.title("converter")
win.geometry("300x500")

def conversion():
    try:
        inches = float(entry_inches.get())
        centi = inches * 2.54
        label_result.config(text=f"length in centimeters is {centi:.4f}cm")
    except:
        messagebox.showerror("Invalid Input", "Please enter a valid number")

label_inch = Label(win, text="Enter the inches you want to convert")
label_inch.pack(pady=25)

entry_inches = Entry(win)
entry_inches.pack(pady=40)

b = Button(win, text="Convert", command=conversion)
b.pack(pady=60)

label_result = Label(win, bg="#6bdea2", fg="#ffffff")
label_result.pack(pady=75)

win.mainloop()