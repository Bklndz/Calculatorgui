import tkinter as tk

def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

window = tk.Tk()
window.title("Calculator")
window.geometry("300x400")

entry = tk.Entry(window, font=("Arial", 24), justify="right")
entry.pack(fill="both", padx=10, pady=10)

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

frame = tk.Frame(window)
frame.pack()

for button in buttons:
    if button == "=":
        action = calculate
    else:
        action = lambda x=button: click(x)

    tk.Button(frame, text=button, width=5, height=2, font=("Arial", 18), command=action).grid(
        row=buttons.index(button)//4,
        column=buttons.index(button)%4
    )

tk.Button(window, text="Clear", font=("Arial", 18), command=clear).pack(fill="both", padx=10, pady=10)

window.mainloop()