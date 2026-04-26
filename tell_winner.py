from variables import WINS_AGAINST
def tellwnr(player, computer):
    if player == computer:
        return "tie"
    elif WINS_AGAINST[player] == computer:
        return "player"
    else:
        return "computer"

