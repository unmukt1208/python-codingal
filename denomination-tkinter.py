from tkinter import *
from tkinter import messagebox

# -------------------------------
# Setting up Main Window
# -------------------------------
root = Tk()
root.title("Denomination Counter")
root.configure(bg="light blue")
root.geometry("650x400")

# -------------------------------
# Adding Labels in Main Window 
# -------------------------------
label1 = Label(
    root,
    text="Hey User! Welcome to Denomination Counter Application.",
    bg="light blue",
    font=("Arial", 12, "bold")
)
label1.place(relx=0.5, y=180, anchor=CENTER)

# -------------------------------
# Function to open messagebox
# -------------------------------
def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denomination count?"
    )
    if MsgBox == "ok":
        topwin()

# -------------------------------
# Adding Button in Main Window
# -------------------------------
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="blue",
    fg="black",
    font=("Arial", 10, "bold")
)
button1.place(relx=0.5, y=240, anchor=CENTER)

# -------------------------------
# Function for opening new/top window
# -------------------------------
def topwin():
    top = Toplevel()
    top.title("Denominations Calculator")
    top.configure(bg="light grey")
    top.geometry("650x600")

    label = Label(top, text="Enter total amount", bg="light grey")
    entry = Entry(top)

    lbl = Label(
        top,
        text="Here are number of notes for each denomination",
        bg="light grey"
    )

    l1 = Label(top, text="200€", bg="light grey")
    l2 = Label(top, text="100€", bg="light grey")
    l3 = Label(top, text="50€", bg="light grey")
    l4 = Label(top, text="20€", bg="light grey")
    l5 = Label(top, text="10€", bg="light grey")
    l6 = Label(top, text="5€", bg="light grey")
    l7 = Label(top, text="0.5c", bg="light grey")
    l8 = Label(top, text="0.2c", bg="light grey")
    l9 = Label(top, text="0.1c", bg="light grey")
    l10 = Label(top, text="0.05c", bg="light grey")
    l11 = Label(top, text="0.02c", bg="light grey")
    l12 = Label(top, text="0.01c", bg="light grey")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    t4 = Entry(top)
    t5 = Entry(top)
    t6 = Entry(top)
    t7 = Entry(top)
    t8 = Entry(top)
    t9 = Entry(top)
    t10 = Entry(top)
    t11 = Entry(top)
    t12 = Entry(top)

    # -------------------------------
    # Calculation Function
    # -------------------------------
    def calculator():
        try:
            amount = float(entry.get())

            note200 = amount // 200
            amount %= 200

            note100 = amount // 100
            amount %= 100

            note50 = amount // 50
            amount %= 50

            note20 = amount // 20
            amount %= 20

            note10 = amount // 10
            amount %= 10

            note5 = amount // 5
            amount %= 5

            note50c = amount * 0.5
            amount %= 0.5

            note20c = amount * 0.2
            amount %= 0.2

            note10c = amount * 0.1
            amount %= 0.1

            note5c = amount * 0.05
            amount %= 0.05

            note2c = amount * 0.02
            amount %= 0.02

            note1c = amount * 0.01
            amount %= 0.01

            

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t4.delete(0, END)
            t5.delete(0, END)
            t6.delete(0, END)
            t7.delete(0, END)
            t8.delete(0, END)
            t9.delete(0, END)
            t10.delete(0, END)
            t11.delete(0, END)
            t12.delete(0, END)

            t1.insert(END, str(note200))
            t2.insert(END, str(note100))
            t3.insert(END, str(note50))
            t4.insert(END, str(note20))
            t5.insert(END, str(note10))
            t6.insert(END, str(note5))
            t7.insert(END, str(note50c))
            t8.insert(END, str(note20c))
            t9.insert(END, str(note10c))
            t10.insert(END, str(note5c))
            t11.insert(END, str(note2c))
            t12.insert(END, str(note1c))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")

    btn = Button(
        top,
        text="Calculate",
        command=calculator,
        bg="blue",
        fg="black"
    )

    # -------------------------------
    # Placing Widgets
    # -------------------------------
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)

    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    l4.place(x=180, y=290)
    l5.place(x=180, y=320)
    l6.place(x=180, y=350)
    l7.place(x=180, y=380)
    l8.place(x=180, y=410)
    l9.place(x=180, y=440)
    l10.place(x=180, y=470)
    l11.place(x=180, y=500)
    l12.place(x=180, y=530)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
    t4.place(x=270, y=290)
    t5.place(x=270, y=320)
    t6.place(x=270, y=350)
    t7.place(x=270, y=380)
    t8.place(x=270, y=410)
    t9.place(x=270, y=440)
    t10.place(x=270, y=470)
    t11.place(x=270, y=500)
    t12.place(x=270, y=530)

    top.mainloop()

# -------------------------------
# Start Main Loop
# -------------------------------
root.mainloop()