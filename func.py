import random 
def get_game():
    player=input("Enter The Choices(Rock,Paper,Scissors):")
    option=["Rock","Paper","Scissors"]
    computer=random.choice(option)
    choices={"Player": player,"Computer":computer}
    return choices

#choice=get_game()
#print(choice)

def check_win(Player,Computer):
    print(f"You Chose {Player} , Computer Chose {Computer}")
    if  Player==Computer:
      return ("Its A Tie....")
    elif Player =="Rock":
        if Computer=="Scissors":
            return("Rock boom Scissors , You Won")
        else:
            return("Scissors Cut Paper , You Lose")
    elif Player =="Paper":
        if Computer=="Rock":
            return("Paper grabs Rock , You Won")
        else:
            return("Scissors cut paper , You Lose")
    elif Player =="Scissors":
        if Computer=="Paper":
            return(" Scissors cut paper, You Won")
        else:
            return("Rock Boom Scissors , You Lose")

chice=get_game()
result=check_win(chice["Player"],chice["Computer"])
print(result)
