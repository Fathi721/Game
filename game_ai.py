import random

# ==================================
# DATA KONDISI NPC
# ==================================

npc = {
    "hp": 35,
    "enemy_distance": 4,
    "ammo": 10,
    "medkit": 1,
    "food": 2
}


# ==================================
# 1. DECISION TREE
# ==================================

def decision_tree(npc):

    if npc["hp"] <= 30:
        if npc["medkit"] > 0:
            return "HEAL"
        else:
            return "RETREAT"

    elif npc["enemy_distance"] <= 5:
        if npc["ammo"] > 0:
            return "ATTACK"
        else:
            return "RETREAT"

    elif npc["food"] <= 0:
        return "SEARCH FOOD"

    else:
        return "PATROL"


print("=== DECISION TREE ===")
print("Decision:", decision_tree(npc))


# ==================================
# 2. BEHAVIOUR TREE
# ==================================

def behaviour_tree(npc):

    # Selector: memilih tindakan berdasarkan prioritas

    # Sequence 1: Memeriksa kesehatan
    if npc["hp"] <= 30 and npc["medkit"] > 0:
        return "HEAL"

    # Sequence 2: Memeriksa ancaman musuh
    elif npc["enemy_distance"] <= 5:
        if npc["ammo"] > 0:
            return "ATTACK"
        else:
            return "RETREAT"

    # Sequence 3: Memeriksa makanan
    elif npc["food"] <= 0:
        return "SEARCH FOOD"

    # Default
    else:
        return "PATROL"


print("\n=== BEHAVIOUR TREE ===")
print("Action:", behaviour_tree(npc))


# ==================================
# 3. FUZZY LOGIC
# ==================================

def fuzzy_logic(npc):

    hp = npc["hp"]
    distance = npc["enemy_distance"]

    # Membership HP
    low_hp = max(0, min(1, (50 - hp) / 50))
    high_hp = max(0, min(1, (hp - 30) / 70))

    # Membership jarak musuh
    enemy_near = max(0, min(1, (10 - distance) / 10))

    # Rule strength
    retreat = min(low_hp, enemy_near)
    attack = min(high_hp, enemy_near)
    heal = low_hp if npc["medkit"] > 0 else 0

    scores = {
        "RETREAT": retreat,
        "ATTACK": attack,
        "HEAL": heal
    }

    decision = max(scores, key=scores.get)

    return decision, scores


print("\n=== FUZZY LOGIC ===")
decision, scores = fuzzy_logic(npc)

print("Scores:", scores)
print("Decision:", decision)


# ==================================
# 4. MARKOV SYSTEMS
# ==================================

states = ["PATROL", "ATTACK", "RETREAT"]

# Transition probability
transition = {
    "PATROL": [0.5, 0.3, 0.2],
    "ATTACK": [0.2, 0.5, 0.3],
    "RETREAT": [0.4, 0.1, 0.5]
}


def markov_system(current_state):

    probabilities = transition[current_state]

    next_state = random.choices(
        states,
        weights=probabilities,
        k=1
    )[0]

    return next_state


print("\n=== MARKOV SYSTEM ===")

current_state = "PATROL"

for i in range(5):

    next_state = markov_system(current_state)

    print(
        "Step", i + 1,
        ":", current_state,
        "->", next_state
    )

    current_state = next_state
