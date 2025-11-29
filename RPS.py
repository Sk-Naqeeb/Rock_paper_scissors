import random # Will need this!

# Constants for each player selection
ROCK     = 'rock'
PAPER    = 'paper'
SCISSORS = 'scissors'

def get_computer_rps():
    value = random.randint(1, 3)
    if(value == 1):
        return ROCK
    elif(value == 2):
        return PAPER
    else:
        return SCISSORS

def get_user_rps():
    rps = int(input("Enter\n1. Rock\n2. Paper\n3. Scissors\n"))
    if (rps == 1):
        return ROCK
    elif(rps == 2):
        return PAPER
    else:
        return SCISSORS
    

def result_check(user, computer):
    if(user == computer):
        print("DRAW")
    elif(user == ROCK and computer == SCISSORS):
        print("You Won")
    elif(user == SCISSORS and computer == ROCK):
        print("You Lost")
    elif(user == ROCK and computer == PAPER):
        print("You Lost")
    elif(user == PAPER and computer == ROCK):
        print("You Won")
    elif(user == PAPER and computer == SCISSORS):
        print("You Lost")
    elif(user == SCISSORS and computer == PAPER):
        print("You Won")
    

def main():
    bot = get_computer_rps()
    player = get_user_rps()
    print("You:"+player+"\t" +"Computer:"+bot)
    result_check(player, bot)

main()