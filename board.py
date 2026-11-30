board = [
{"name": "Start", "type": "start"},
{"name": "Kiryat Shmona", "type": "property", "price": 60, "rent": 15, "owner": None},
{"name": "Safed", "type": "property", "price": 80, "rent": 20, "owner": None},
{"name": "Tiberias", "type": "property", "price": 100, "rent": 25, "owner": None},
{"name": "Income Tax", "type": "tax", "amount": 150},
{"name": "Galilee Train Station", "type": "property", "price": 200, "rent": 50, "owner": None},
{"name": "Acre", "type": "property", "price": 120, "rent": 30, "owner": None},
{"name": "Nahariya", "type": "property", "price": 140, "rent": 35, "owner": None},
{"name": "Karmiel", "type": "property", "price": 140, "rent": 35, "owner": None},
{"name": "Haifa", "type": "property", "price": 180, "rent": 45, "owner": None},
{"name": "Hadera", "type": "property", "price": 180, "rent": 45, "owner": None},
{"name": "Netanya", "type": "property", "price": 200, "rent": 50, "owner": None},
{"name": "Free Parking", "type": "parking"},
{"name": "Ashkelon", "type": "property", "price": 220, "rent": 55, "owner": None},
{"name": "Ashdod", "type": "property", "price": 240, "rent": 60, "owner": None},
{"name": "Beer Sheva", "type": "property", "price": 260, "rent": 65, "owner": None},
{"name": "Municipal Tax", "type": "tax", "amount": 100},
{"name": "Gush Dan Train Station", "type": "property", "price": 200, "rent": 50, "owner": None},
{"name": "Rehovot", "type": "property", "price": 260, "rent": 65, "owner": None},
{"name": "Rishon LeZion", "type": "property", "price": 280, "rent": 70, "owner": None},
{"name": "Ramat Gan", "type": "property", "price": 300, "rent": 75, "owner": None},
{"name": "Herzliya", "type": "property", "price": 320, "rent": 80, "owner": None},
{"name": "Tel Aviv-Yafo", "type": "property", "price": 350, "rent": 90, "owner": None},
{"name": "Jerusalem", "type": "property", "price": 400, "rent": 100, "owner": None},
]

def find_loc_in_board(location):
    return board[location]