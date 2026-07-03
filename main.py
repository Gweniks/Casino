"""
Lucky Star Casino
Prosty slot machine na zaliczenie
"""

# importy
from player import Gracz
from slot_machine import zakrec, oblicz_wygrana
from display import (
    wyczysc_ekran, naglowek, pokaz_tabele_wyplat,
    animacja_krecenia, pokaz_wygrana, pokaz_przegrana,
    ostrzezenie_dlug, koniec_gry, statystyki_sesji
)

def pobierz_imie():
    wyczysc_ekran()
    print("=" * 40)
    print("     WITAJ W LUCKY STAR CASINO!")
    print("=" * 40)
    imie = input("\nJak masz na imię? ").strip()
    if imie == "":
        imie = "Gracz"
    return imie


def wybierz_zaklad(gracz):
    print("\nIle chcesz obstawić?")
    opcje = gracz.dostepne_zaklady()

    for i in range(len(opcje)):
        print(f"  {i+1}. {opcje[i]} monet")
    print("  0. Wyjdź")

    while True:
        try:
            wybor = int(input("\nTwój wybór: "))
            if wybor == 0:
                return None
            if 1 <= wybor <= len(opcje):
                return opcje[wybor-1]
            else:
                print("Zły numer!")
        except:
            print("Wpisz liczbę!")


def graj_runde(gracz, zaklad):
    # obstaw
    gracz.obstaw(zaklad)

    # losowanie
    symbole = zakrec()
    animacja_krecenia(symbole)

    # wygrana
    wygrana = oblicz_wygrana(symbole, zaklad)

    if wygrana > 0:
        # zwracamy zakład + wygrana
        gracz.dodaj_wygrana(zaklad + wygrana)
        pokaz_wygrana(wygrana)
    else:
        pokaz_przegrana(zaklad)

    if gracz.czy_w_dlugu():
        ostrzezenie_dlug(gracz.monety)


# ==================== GŁÓWNA PĘTLA ====================
wyczysc_ekran()
imie = pobierz_imie()
gracz = Gracz(imie)

while True:
    wyczysc_ekran()
    naglowek(gracz.imie, gracz.status())

    if gracz.czy_zbankrutowal():
        koniec_gry(gracz.monety, gracz.rundy, gracz.wygrane, gracz.przegrane)
        input("\nNaciśnij Enter żeby wyjść...")
        break

    print("\nCo robimy?")
    print("1. Zagraj na automatach")
    print("2. Pokaż tabelę wypłat")
    print("0. Wyjdź z kasyna")

    akcja = input("\nWybór: ").strip()

    if akcja == "0":
        statystyki_sesji(gracz.monety, gracz.rundy, gracz.wygrane, gracz.przegrane)
        break

    elif akcja == "1":
        wyczysc_ekran()
        naglowek(gracz.imie, gracz.status())

        zaklad = wybierz_zaklad(gracz)
        if zaklad is None:
            continue

        graj_runde(gracz, zaklad)
        input("\nNaciśnij Enter żeby kontynuować...")

    elif akcja == "2":
        pokaz_tabele_wyplat()
        input("\nNaciśnij Enter żeby wrócić...")

    else:
        print("Nie rozumiem...")
        input("Naciśnij Enter...")