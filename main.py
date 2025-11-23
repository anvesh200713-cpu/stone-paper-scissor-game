import tkinter as tk
from tkinter import messagebox
import random

def playround(userchoice):
    global userscore, compscore

    choices = ["stone", "paper", "scissor"]
    compchoice = random.choice(choices)

    userlabel.config(text=f"You chose: {userchoice.capitalize()}")
    complabel.config(text=f"Computer chose: {compchoice.capitalize()}")

    if userchoice == compchoice:
        result = "It's a Draw!"
    elif (userchoice == "stone" and compchoice == "scissor") or \
         (userchoice == "paper" and compchoice == "stone") or \
         (userchoice == "scissor" and compchoice == "paper"):
        result = "You Win this round!"
        userscore += 1
    else:
        result = "Computer Wins this round!"
        compscore += 1

    resultlabel.config(text=result)
    scorelabel.config(text=f"Score → You: {userscore}  |  Computer: {compscore}")

def resetgame():
    global userscore, compscore
    userscore = 0
    compscore = 0
    userlabel.config(text="You chose: -")
    complabel.config(text="Computer chose: -")
    resultlabel.config(text="Result will appear here")
    scorelabel.config(text=f"Score → You: {userscore}  |  Computer: {compscore}")

def exitgame():
    if messagebox.askyesno("Exit", "Do you really want to quit?"):
        root.destroy()

root = tk.Tk()
root.title("Stone - Paper - Scissor")
root.geometry("420x350")
root.resizable(False, False)

userscore = 0
compscore = 0

titlelabel = tk.Label(root, text="Stone - Paper - Scissor", font=("Arial", 18, "bold"))
titlelabel.pack(pady=10)

userlabel = tk.Label(root, text="You chose: -", font=("Arial", 12))
userlabel.pack(pady=5)

complabel = tk.Label(root, text="Computer chose: -", font=("Arial", 12))
complabel.pack(pady=5)

resultlabel = tk.Label(root, text="Result will appear here", font=("Arial", 13, "bold"), fg="blue")
resultlabel.pack(pady=10)

scorelabel = tk.Label(root, text=f"Score → You: {userscore}  |  Computer: {compscore}", font=("Arial", 12))
scorelabel.pack(pady=5)

buttonbox = tk.Frame(root)
buttonbox.pack(pady=15)

stonebtn = tk.Button(buttonbox, text="Stone", width=10, font=("Arial", 11),
                     command=lambda: playround("stone"))
stonebtn.grid(row=0, column=0, padx=10)

paperbtn = tk.Button(buttonbox, text="Paper", width=10, font=("Arial", 11),
                     command=lambda: playround("paper"))
paperbtn.grid(row=0, column=1, padx=10)

scissorbtn = tk.Button(buttonbox, text="Scissor", width=10, font=("Arial", 11),
                       command=lambda: playround("scissor"))
scissorbtn.grid(row=0, column=2, padx=10)

bottombox = tk.Frame(root)
bottombox.pack(pady=10)

resetbtn = tk.Button(bottombox, text="Reset", width=10, command=resetgame)
resetbtn.grid(row=0, column=0, padx=15)

exitbtn = tk.Button(bottombox, text="Exit", width=10, command=exitgame)
exitbtn.grid(row=0, column=1, padx=15)

root.mainloop()
