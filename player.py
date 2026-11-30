def create_player(name,balance=150):
    return {"name":name,"balance":balance,"location":0}

def update_player_loc(player_dict,location):
    player_dict["location"] = location