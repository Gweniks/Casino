import time
import os

# funkcja do czyszczenia ekranu
def wyczysc_ekran():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def naglowek(imie, status):
    print("=" * 40)
    print("     🎰 LUCKY STAR CASINO 🎰")
    print("=" * 40)
    print(f" Gracz: {imie}")
    print(f" {status}")
    print("=" * 40)


def pokaz_tabele_wyplat():
    print("\nTABELA WYPŁAT:")
    print("-" * 30)
    print("1 2 3 4  -> x2")
    print("5 6      -> x2")
    print("7        -> x3")
    print("🍒       -> x4")
    print("⭐       -> x6")
    print("💎       -> x12")
    print("🌸       -> x50")
    print("-" * 30)


def animacja_krecenia(symbole):
    s1, s2, s3 = symbole
    print("\nKręcę bębnami...\n")
    time.sleep(0.4)
    
    print("  [ ? | ? | ? ]")
    time.sleep(0.7)
    print(f"  [ {s1} | ? | ? ]")
    time.sleep(0.7)
    print(f"  [ {s1} | {s2} | ? ]")
    time.sleep(0.7)
    print(f"  [ {s1} | {s2} | {s3} ]")
    print()


def pokaz_wygrana(kwota):
    print(f"🎉 WYGRANA! +{kwota} monet!")


def pokaz_przegrana(zaklad):
    print(f"😞 Przegrałeś {zaklad} monet.")


def ostrzezenie_dlug(monety):
    print(f"\n⚠️ Jesteś na minusie! ({monety} monet)")


def koniec_gry(monety, rundy, wygrane, przegrane):
    print("\n" + "="*40)
    print("     KONIEC GRY - ZBANKRUTOWAŁEŚ")
    print("="*40)
    print(f"Saldo: {monety}")
    print(f"Rundy: {rundy}")
    print(f"Wygrano razem: {wygrane}")
    print(f"Przegrano razem: {przegrane}")
    print("="*40)


def statystyki_sesji(monety, rundy, wygrane, przegrane):
    print("\n" + "="*40)
    print("     DO WIDZENIA!")
    print("="*40)
    print(f"Saldo końcowe: {monety}")
    print(f"Rundy rozegrane: {rundy}")
    print(f"Wygrane: {wygrane} | Przegrane: {przegrane}")
    print("="*40)