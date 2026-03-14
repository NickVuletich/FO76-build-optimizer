# Programmer: Nicholas Vuletich
# Date: 03-12-2026

class Build:

    def __init__(self):

        self.player = {
            "level": 50,
            "special": {
                "STR": 5,
                "PER": 5,
                "END": 5,
                "CHA": 5,
                "INT": 5,
                "AGI": 5,
                "LCK": 5
            }
        }

        self.weapon = {
            "name": None,
            "level": None,
            "legendary": []
        }

        self.armor = {
            "helmet": None,
            "chest": None,
            "left_arm": None,
            "right_arm": None,
            "left_leg": None,
            "right_leg": None
        }

        self.perks = []
        self.legendary_perks = []