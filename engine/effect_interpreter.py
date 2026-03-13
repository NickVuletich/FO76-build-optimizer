# Programmer: Nicholas Vuletich
# Date: 03-12-2026

def apply_effect(effect, stats):

    effect_type = effect["type"]
    stat = effect["stat"]

    if effect_type == "add":
        stats[stat] += effect["value"]
    elif effect_type == "multiply":
        stats[stat] *= effect["value"]
    elif effect_type == "set":
        stats[stat] = effect["value"]
    elif effect_type == "scale_with_health":
        health = stats["health_percent"]
        bonus = (1 - health) * effect["max_bonus"]
        stats[stat] = bonus
    
    return stats
