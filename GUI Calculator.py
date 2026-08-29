import tkinter as tk

# Variables
first_number = None
operator = None


# ---------------- FUNCTIONS ----------------

def number_click(number):
    display.insert(tk.END, number)


def operation_click(op):
    global first_number, operator

    try:
        first_number = float(display.get())
        operator = op
        display.delete(0, tk.END)

    except ValueError:
        display.delete(0, tk.END)
        display.insert(0, "Error")


def calculate():
    global first_number, operator

    try:
        second_number = float(display.get())

        if operator == "+":
            result = first_number + second_number

        elif operator == "-":
            result = first_number - second_number

        elif operator == "*":
            result = first_number * second_number

        elif operator == "/":
            if second_number == 0:
                display.delete(0, tk.END)
                display.insert(0, "Error")
                return

            result = first_number / second_number

        display.delete(0, tk.END)
        display.insert(0, result)

    except (ValueError, TypeError):
        display.delete(0, tk.END)
        display.insert(0, "Error")


def clear():
    display.delete(0, tk.END)


def delete():
    current = display.get()

    display.delete(0, tk.END)
    display.insert(0, current[:-1])


# ---------------- WINDOW ----------------

window = tk.Tk()

window.title("Calculator")
window.geometry("300x400")


# ---------------- DISPLAY ----------------

display = tk.Entry(
    window,
    font=("Arial", 24),
    justify="right"
)

display.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=10,
    pady=10,
    sticky="nsew"
)


# ---------------- BUTTONS ----------------

button_7 = tk.Button(
    window,
    text="7",
    font=("Arial", 18),
    command=lambda: number_click(7)
)
button_7.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")


button_8 = tk.Button(
    window,
    text="8",
    font=("Arial", 18),
    command=lambda: number_click(8)
)
button_8.grid(row=1, column=1, padx=5, pady=5, sticky="nsew")


button_9 = tk.Button(
    window,
    text="9",
    font=("Arial", 18),
    command=lambda: number_click(9)
)
button_9.grid(row=1, column=2, padx=5, pady=5, sticky="nsew")


button_divide = tk.Button(
    window,
    text="/",
    font=("Arial", 18),
    command=lambda: operation_click("/")
)
button_divide.grid(row=1, column=3, padx=5, pady=5, sticky="nsew")


button_4 = tk.Button(
    window,
    text="4",
    font=("Arial", 18),
    command=lambda: number_click(4)
)
button_4.grid(row=2, column=0, padx=5, pady=5, sticky="nsew")


button_5 = tk.Button(
    window,
    text="5",
    font=("Arial", 18),
    command=lambda: number_click(5)
)
button_5.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")


button_6 = tk.Button(
    window,
    text="6",
    font=("Arial", 18),
    command=lambda: number_click(6)
)
button_6.grid(row=2, column=2, padx=5, pady=5, sticky="nsew")


button_multiply = tk.Button(
    window,
    text="*",
    font=("Arial", 18),
    command=lambda: operation_click("*")
)
button_multiply.grid(row=2, column=3, padx=5, pady=5, sticky="nsew")


button_1 = tk.Button(
    window,
    text="1",
    font=("Arial", 18),
    command=lambda: number_click(1)
)
button_1.grid(row=3, column=0, padx=5, pady=5, sticky="nsew")


button_2 = tk.Button(
    window,
    text="2",
    font=("Arial", 18),
    command=lambda: number_click(2)
)
button_2.grid(row=3, column=1, padx=5, pady=5, sticky="nsew")


button_3 = tk.Button(
    window,
    text="3",
    font=("Arial", 18),
    command=lambda: number_click(3)
)
button_3.grid(row=3, column=2, padx=5, pady=5, sticky="nsew")


button_minus = tk.Button(
    window,
    text="-",
    font=("Arial", 18),
    command=lambda: operation_click("-")
)
button_minus.grid(row=3, column=3, padx=5, pady=5, sticky="nsew")


button_0 = tk.Button(
    window,
    text="0",
    font=("Arial", 18),
    command=lambda: number_click(0)
)
button_0.grid(row=4, column=0, padx=5, pady=5, sticky="nsew")


button_decimal = tk.Button(
    window,
    text=".",
    font=("Arial", 18),
    command=lambda: number_click(".")
)
button_decimal.grid(row=4, column=1, padx=5, pady=5, sticky="nsew")


button_clear = tk.Button(
    window,
    text="C",
    font=("Arial", 18),
    command=clear
)
button_clear.grid(row=4, column=2, padx=5, pady=5, sticky="nsew")


button_plus = tk.Button(
    window,
    text="+",
    font=("Arial", 18),
    command=lambda: operation_click("+")
)
button_plus.grid(row=4, column=3, padx=5, pady=5, sticky="nsew")


button_delete = tk.Button(
    window,
    text="Del",
    font=("Arial", 18),
    command=delete
)
button_delete.grid(row=5, column=0, padx=5, pady=5, sticky="nsew")


button_equals = tk.Button(
    window,
    text="=",
    font=("Arial", 18),
    command=calculate
)
button_equals.grid(
    row=5,
    column=1,
    columnspan=3,
    padx=5,
    pady=5,
    sticky="nsew"
)


# Make rows and columns expand
for i in range(6):
    window.rowconfigure(i, weight=1)

for i in range(4):
    window.columnconfigure(i, weight=1)


# ---------------- RUN PROGRAM ----------------

window.mainloop()