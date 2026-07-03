# 🎰 Lucky Star Casino

Konsolowy symulator automatu do gry (slot machine) napisany w Pythonie.

**Autor:** Kacper Stachurski aka Gweniks  
**Język:** Python 3.10+  
**Przedmiot:** Pracownia programowania

---

## 📋 Opis aplikacji

Lucky Star Casino to gra tekstowa uruchamiana w terminalu. Gracz zaczyna ze **100 monetami** i może obstawiać zakłady na automacie do gry. Trzy takie same symbole na bębnach oznaczają wygraną — im rzadszy symbol, tym większa nagroda. Gra kończy się gdy gracz osiągnie limit długu (**-2000 monet**).

### Funkcje aplikacji

- 🎰 Animowany automat do gry (symbole odkrywane po kolei)
- 💰 System monet i zakładów (10 / 20 / 50 / 100 / 200 / 500)
- 💳 System długu z limitem -2000 monet
- 📊 Statystyki sesji po zakończeniu gry
- 📋 Tabela wypłat dostępna w menu

---

## 📁 Struktura repozytorium

```
casino/
├── main.py          # Główna pętla gry i menu
├── player.py        # Klasa gracza, saldo, dług
├── slot_machine.py  # Logika bębnów, symbole, wypłaty
├── display.py       # Interfejs użytkownika, animacje
└── README.md        # Dokumentacja
```

---

## ▶️ Jak uruchomić aplikację

### Wymagania

- Python **3.10** lub nowszy
- Brak zewnętrznych bibliotek — tylko biblioteka standardowa

### Uruchomienie

1. Pobierz lub sklonuj repozytorium:

```bash
git clone https://github.com/TWOJ_LOGIN/casino.git
cd casino
```

2. Uruchom aplikację:

```bash
python main.py
```

3. Wpisz swoje imię i graj!

---

## 🎮 Jak grać

1. Po uruchomieniu podaj swoje imię
2. W menu głównym wybierz **„Zagraj w sloty"**
3. Wybierz kwotę zakładu
4. Obserwuj jak bębny odkrywają symbole jeden po drugim
5. Trzy takie same = wygrana!

### Tabela wypłat

| Symbole          | Mnożnik    |
|------------------|------------|
| 1, 2, 3, 4       | x2         |
| 5, 6             | x2         |
| 7                | x3         |
| 🍒               | x4         |
| ⭐               | x6         |
| 💎               | x12        |
| 🌸               | x50        |

### System długu

Gdy skończą Ci się monety, możesz grać dalej — ale na dług. Limit długu wynosi **-2000 monet**. Po jego przekroczeniu gra kończy się automatycznie.

---

## 🛠️ Szczegóły techniczne

Aplikacja napisana jest obiektowo z podziałem na moduły:

- **`Player`** — klasa reprezentująca gracza, przechowuje saldo i historię gry
- **`spin()`** — losuje symbole z wagami (rzadsze symbole mają mniejszą szansę)
- **`calculate_payout()`** — oblicza wygraną na podstawie wylosowanych symboli
- **`animate_spin()`** — symuluje obrót bębnów z użyciem `time.sleep()`

Losowanie symboli używa `random.choices()` z wagami, dzięki czemu rzadsze symbole (💎, 🌸) wypadają znacznie rzadziej niż cyfry.
