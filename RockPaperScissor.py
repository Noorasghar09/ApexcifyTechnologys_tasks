import random
import tkinter as tk


# Game logic
def play(choice):
    ai_choice = random.choice(["Rock", "Paper", "Scissors"])
    result = ""

    if choice == ai_choice:
        result = "It's a Tie!"
    elif (choice == "Rock" and ai_choice == "Scissors") or \
         (choice == "Paper" and ai_choice == "Rock") or \
         (choice == "Scissors" and ai_choice == "Paper"):
        result = "You Win 🎉"
    else:
        result = "AI Wins 😢"

    result_label.config(text=f"You chose: {choice}\nAI chose: {ai_choice}\n\n{result}")

root = tk.Tk()
root.title("Rock-Paper-Scissors")

tk.Label(root, text="Rock-Paper-Scissors Game", font=("Arial", 16)).pack(pady=10)

frame = tk.Frame(root)
frame.pack()
tk.Button(frame, text="Rock", width=12, command=lambda: play("Rock")).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Paper", width=12, command=lambda: play("Paper")).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Scissors", width=12, command=lambda: play("Scissors")).grid(row=0, column=2, padx=5)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

root.mainloop()












# #Without UI

# print("Rock-Paper-Scissor Game AI Powered")
# print("___________________________________")
# print("Rules")
# print("The game take 3 turns and then it will decide the winner")
# AI = 0
# human = 0
# valid = ["r", "p", "s"]

# for i in range(3):
#     print("select one of the 3")
#     print(" ")
#     h = input("r, p, s    =      ")
#     while h not in valid:
#         print("Invalid input. Please enter correct answer from choices  ")
#         h = input("r, p, s    =      ")

#     a = random.choice(["r", "p", "s"])
    
#     print(a)
#     if(h == "r" and a =="p"):
#         AI += 1
#     elif(h == "p" and a =="r"):
#         human +=1
#     elif(h == "s" and a =="r"):
#         AI +=1
#     elif(h == "r" and a =="s"):
#         human +=1
#     elif(h == "p" and a =="s"):
#         AI +=1
#     elif(h == "s" and a =="p"):
#         human +=1
# print("\nFinal Result:")
# if(human > AI):
#     print("🎉 You Win")
# elif(AI > human):
#     print("😢 You Lose")
# else:
#     print("🤝 It's a Tie")