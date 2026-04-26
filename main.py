from plyr_input import playrin
from computrchoice import get_computer_choice
from tell_winner import tellwnr

def menu():
    print("\n ____________________________________")
    print("   Stone–Paper–Scissors  ")
    print(" ______________________________________")
    while True:
        print("\n  Your choices: stone | paper | scissors | back")
        player_input = input("  Your pick: ").lower()
 
        if player_input == "back":
            break
        player, computer, result = playrin(player_input)
 
        if result == "invalid":
            print(" Invalid input! Type stone, paper, or scissors.")
            continue
        print("Your pick:",player_input,"Computer's pick:",computer)
        if result == "player":
            print("  You WIN!")
        elif result == "computer":
            print("  Computer WINS!")
        else:
            print(" It's a DRAW!")

menu()