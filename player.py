"""
Prosty moduł z graczem
"""

START_COINS = 100
MAX_DEBT = -2000
BET_OPTIONS = [10, 20, 50, 100, 200, 500]

class Gracz:
    def __init__(self, imie):
        self.imie = imie
        self.monety = START_COINS
        self.wygrane = 0
        self.przegrane = 0
        self.rundy = 0

    def czy_w_dlugu(self):
        return self.monety < 0

    def czy_zbankrutowal(self):
        return self.monety <= MAX_DEBT

    def obstaw(self, ile):
        """obstawianie zakładu"""
        if self.czy_zbankrutowal():
            return False
        self.monety -= ile
        self.przegrane += ile
        self.rundy += 1
        return True

    def dodaj_wygrana(self, ile):
        self.monety += ile
        self.wygrane += ile

    def dostepne_zaklady(self):
        return BET_OPTIONS

    def status(self):
        if self.monety < 0:
            return f"Monety: {self.monety} (DŁUG!! limit {MAX_DEBT})"
        return f"Monety: {self.monety}"