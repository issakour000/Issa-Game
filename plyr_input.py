from variables import CHOICES
from computrchoice import get_computer_choice
from tell_winner import tellwnr

def playrin(player_input):
    player = player_input.lower()
    if player not in CHOICES:
        return None,None,"invalid"
    computer = get_computer_choice()
    result = tellwnr(player, computer)
    return player, computer, result