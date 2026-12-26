print("Welcome to the Rock Paper Scissors Game!\n")
choice1=input("Press Enter to continue .. or type (Help) to see the rules\n").capitalize()

#Checking the user's option:
if choice1=="Help":
    print("""

    ******RULES OF THE GAME******
    1- You choose and the Computer chooses.
    2- Rock smashes Scissors => Rock wins.
    3- Scissors cut Paper => Scissors wins.
    4- Paper covers Rock =>  Paper wins. 

    """)

#Creating a random number and a random sign:
import random
randomnumber= random.randint(1,3)
if randomnumber==1: #Rock
    randomnumber="✊"
elif randomnumber==2: #Paper
    randomnumber="🖐️"
elif randomnumber ==3:#Scissors
    randomnumber="✌️"

userchoice= input("Please enter your choice: (Rock) (Paper) (Scissors) \n").lower()

#Converting the text to emojies:

if userchoice=="rock":
    userchoice= "✊"
elif userchoice=="paper":
     userchoice="🖐️"
elif userchoice=="scissors":
    userchoice="✌️"

#Creating all possibilities
    
if userchoice == "✊":

    if randomnumber=="✊":
        print(f"You chose {userchoice}  and I also chose {randomnumber} . So it's a draw!")
    elif randomnumber=="🖐️":
        print(f"You chose {userchoice}  and I chose {randomnumber} . So I win Haha!")
    else:
        print(f"You chose {userchoice}  and I chose {randomnumber} . So U win! ;)")


elif userchoice=="🖐️":
    if randomnumber=="✊":
        print(f"You chose {userchoice}  and I chose {randomnumber} . So U win ;)")
    elif randomnumber=="🖐️":
        print(f"You chose {userchoice}  and I also chose {randomnumber} . So it's a draw!")
    else:
        print(f"You chose {userchoice}  and I chose {randomnumber} . So I win Haha! ")

elif userchoice=="✌️":
    if randomnumber=="✊":
        print(f"You chose {userchoice}  and I chose {randomnumber} . So I win Haha!")
    elif randomnumber=="🖐️":
        print(f"You chose {userchoice}  and I chose {randomnumber} . So U win! ;)")
    else:
        print(f"You chose {userchoice}  and I also chose {randomnumber} . So it's a draw.")


#In case the user chose another option:

else:
    print(f"Invalid choice. {userchoice}  is not one of the options. Start the program again and choose a valid option.")