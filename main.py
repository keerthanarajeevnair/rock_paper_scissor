import random
def get_choices():
    player_choice=input('enter your choice (rock, paper,scissor)')
    options=['rock','paper','scissors']
    computer_choice=random.choice(options)
    choices={'player': player_choice, "computer":computer_choice}
    return choices
