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

if computer== you:
    print("It's Draw")

else:
    if computer==1 and you ==0: # 1
        print("You won \n One more time")

    elif computer==0 and you ==1: #-1
        print("You lose \n I know you are a dumb in this game ")    

    elif computer==1 and you ==2: #-1
        print("You lose \n I know you are a dumb in this game ")        

    elif computer==2 and you ==1: # 1
        print("You won \n One more time")       

    elif computer==2 and you ==0: # 2
        print("You lose \n I know you are a dumb in this game ")       

    elif computer==0 and you ==2: #-2
        print("You won \n One more time")

    
              