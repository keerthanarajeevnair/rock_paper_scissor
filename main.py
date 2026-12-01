import random
def get_choices():
    player_choice=input('enter your choice (rock, paper,scissors)')
    options=['rock','paper','scissors']
    computer_choice=random.choice(options)
    choices={'player': player_choice, "computer":computer_choice}
    return choices
def final_result(player_choice, computer_choice):
    print(computer_choice)
    if player_choice==computer_choice:
        print("It's a tie")
    elif player_choice== 'rock':
        if computer_choice=='scissors':
            print('you win')
        else:
            print('you lose')
    elif player_choice== 'paper':
        if computer_choice=='rock':
            print('you win')
        else:
            print('you lose')
    elif player_choice=='scissors':
        if computer_choice=='paper':
            print('you win')
        else:
            print('you lose')  
choose=get_choices()
final_result(choose['player'],choose['computer'])