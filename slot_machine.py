import random

# symbole w slocie
symbole = {
    "1": 12, "2": 12, "3": 12, "4": 12,
    "5": 10, "6": 10, "7": 8,
    "🍒": 6, "⭐": 4, "💎": 2, "🌸": 1
}

# wypłaty
wypłaty = {
    "1": 2, "2": 2, "3": 2, "4": 2,
    "5": 2, "6": 2, "7": 3,
    "🍒": 4, "⭐": 6, "💎": 12, "🌸": 50
}


def losuj_symbol():
    """losuje jeden symbol z wagami"""
    klucze = list(symbole.keys())
    wagi = list(symbole.values())
    return random.choices(klucze, weights=wagi, k=1)[0]


def zakrec():
    """kręci bębnami"""
    return (losuj_symbol(), losuj_symbol(), losuj_symbol())


def oblicz_wygrana(symbole3, zaklad):
    s1, s2, s3 = symbole3
    
    # tylko jak wszystkie trzy takie same
    if s1 == s2 == s3:
        mnoznik = wypłaty.get(s1, 2)
        return zaklad * mnoznik
    
    return 0