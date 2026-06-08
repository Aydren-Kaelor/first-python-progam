import random 
# paper = 1
#  Rock = 2
# Seccisors = 0 dict = dictionary and str string
computer = random.randint(0 , 2)
youstr = input("Enter you choice: ").strip().lower()
youdict = {
    "p" : 1,
    "r" :  2,
    "s" : 0
}
reverseDict = {1: "Paper", 2 : "Rock", 0 : "Secissors" }

you = youdict[youstr]

# By now we have two numbers (Variables) you and computer
print(f"You choose {reverseDict[you]}\nComputer choose {reverseDict[computer]}")

if computer - you == -1 or computer - you ==2:
    print("You lose")

elif computer== you:
    print("Draw")

else:
    print("You won")        