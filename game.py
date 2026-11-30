import board
import player
import random

def play_game():
    user1_name =  input("enter first name ")
    user2_name =  input("enter second name ")
    player1 = player.create_player(user1_name)
    player2 = player.create_player(user2_name)
    is_bankroped = 0
    while is_bankroped !=-1:
        if play_turn(player1,player2) ==-1:
            is_bankroped = -1
        elif play_turn(player2,player1)==-1:
            is_bankroped=-1
    winner = player1 if player1["balance"]>player2["balance"] else player2
    print(f"Game Over! The winner {winner["name"]}")

def play_turn(current_player,other_player):
    print(f"{current_player["name"]} turn | Balance: {current_player["balance"]} NIS")
    user_choice = input("Press Enter to roll ")
    while user_choice != "":
        print("Wrong format! Press Enter to roll")
        user_choice = input("Press Enter to roll ")
    sum1,sum2 = roll_dice()
    new_location = (current_player["location"]+sum1+sum2) % len(board.board)
    if new_location<current_player["location"]:
        current_player["balance"] +=200 
    player.update_player_loc(current_player,new_location)
    print(f"Dice: {sum1} + {sum2} = {sum1+sum2} | Landed on: {board.find_loc_in_board(new_location)["name"]}")
    place = board.find_loc_in_board(new_location)
    if place["type"] in ["parking","start"]:
        return
    if manage_location(new_location,current_player,other_player) == -1:
        return -1

def roll_dice():
    return random.randint(1,6),random.randint(1,6)

def manage_location(new_location,current_player,other_player):
    place = board.find_loc_in_board(new_location)
    tax = check_for_tax(place,current_player)
    if tax == -1:
        return -1
    elif tax == 1:
        return
    if place["owner"] and place["owner"] != current_player["name"]:
        rent = place["rent"]
        if current_player["balance"]<rent:
            return -1
        current_player["balance"] -=rent
        other_player["balance"] += rent
        print(f"{current_player["name"]} paid {other_player["name"]} {rent} NIS in rent.")
        return
    elif place["owner"]:
        return    
    if place["price"]>current_player["balance"]:
        return
    buy_choice =""
    while buy_choice not in ["y","n"]:
        buy_choice = input(f"Buy {place["name"]} for {place["price"]} NIS? [y/n]:")
    if buy_choice=="y":
        make_purches(current_player,place,other_player)

def check_for_tax(place,current_player):
    if place.get("amount"):
        if current_player["balance"] < place["amount"]:
            return -1
        current_player["balance"]-=place["amount"]
        print(f"{current_player["name"]} paid {place["amount"]} NIS")
        return 1
        
def make_purches(current_player,place,other_player):
    current_player["balance"]-=place["price"]
    board.board[current_player["location"]]["owner"]=current_player["name"]
    print(f"{current_player["name"]} bought {place["name"]}.")    
    print(f"Balances: {current_player["name"]} {current_player["balance"]} NIS | {other_player["name"]} {other_player["balance"]} NIS")
   
if __name__=="__main__":
    try:
        play_game() 
    except KeyboardInterrupt:
        print("goodby :)")