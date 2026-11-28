import random

LOCATION = [
    "Забуті катакомби Ешборну",
    "Кришталева безодня",
    "Кузня тіней"

]

CLASSES = {
    "Воїн": {"hp": 120, "attack": 18, "item": "Сталевий щит"},
    "Маг": {"hp": 80, "attack": 26, "item": "Ручний посох"},
    "Слідопит": {"hp": 100, "attack": 22, "item": "Лук"}
}

def create_hero(name, hero_class):
    if hero_class not in CLASSES:
        create_hero = "Воїн"
        base = CLASSES[hero_class]
    return {
        "name": name,
        "class": hero_class,
        "hp": base["hp"],
        "attack": base["attack"],
        "inventory": [base["item"],"Зілля лікування"],
        "start_locaton": random.choice(LOCATION)
        }

def show_stats(hero):
    print(f"\n--- {hero['name']} ({hero['class']})---")
    print(f"HP: {hero['hp']} |Атака: {hero['attack']}")
    print("Інвентар:",", ".join(hero["inventory"]))
    print("Стартова локація", hero["start_locaton"])