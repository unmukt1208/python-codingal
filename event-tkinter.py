import random
from tkinter import *
window = Tk()
window.title("Fun Event Demo")
window.geometry("250x200")

score = 0
colors = ['orange', 'yellow', 'blue', 'green', 'red', 'black', 'white']

def handle_keypress(event):
    window.config(bg=random.choice(colors))

def handle_click(event):
    global score
    score += 1
    button.config(text=f'Clicked: {score} times!')

button = Button(window, text='Click me to score', font=('Aerial', 12, 'bold'), bg='white')
button.pack(expand=True)
window.bind('<Key>', handle_keypress)
button.bind('<Button-1>', handle_click)
window.mainloop()