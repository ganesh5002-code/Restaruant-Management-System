from tkinter import *
from tkinter import messagebox
import random

window = Tk()
window.title("rock paper scissors")
window.geometry("400x400")

moves = ['rock', 'paper', 'scissors']

def gameplay_logic(user_choice):

    computer_choice = random.choice(moves)
    match_text = f"Your choice is {user_choice} and the computer's choice is {computer_choice}\n"

    if user_choice == computer_choice:
        match_text +=  "The match is a tie"

    
    elif(
        (user_choice == 'rock' and computer_choice == 'scissors') or   
        (user_choice == 'scissors' and computer_choice == 'paper') or
        (user_choice == 'paper' and computer_choice == 'rock')
    ):
        match_text +=  "You won"

    else:
        match_text +=  "You lost"

    match_label.config(text=match_text)



title_label = Label(window, text="Rock Paper Scissors Game", font=("Arial", 16))
title_label.pack(pady=20)


button_frame = Frame(window)
button_frame.pack(pady=20)

rock_button = Button(button_frame, text="Rock", width=10, command=lambda: gameplay_logic("rock"))
rock_button.grid(row=0, column=0, padx=10)

paper_button = Button(button_frame, text="Paper", width=10, command=lambda: gameplay_logic("paper"))
paper_button.grid(row=0, column=1, padx=10)

scissors_button = Button(button_frame, text="Scissors", width=10, command=lambda: gameplay_logic("scissors"))
scissors_button.grid(row=0, column=2, padx=10)

match_label = Label(window, text="", font=("Arial", 12), justify="center")
match_label.pack(pady=30)

window.mainloop()


    
        


