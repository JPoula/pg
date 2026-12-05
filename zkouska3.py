# Příklad 3: OOP - dědičnost a polymorfismus
#
# Půjčovna vozidel. Třída Vozidlo je již hotová, NEMĚŇTE ji.
#
# 1. Vytvořte třídu Auto, která dědí od třídy Vozidlo.
#    - konstruktor přijímá navíc parametr pocet_mist (počet míst k sezení)
#    - metoda cena_pujceni(pocet_dni): při půjčení na 7 a více dní dostane zákazník
#      slevu 10 % z ceny spočítané metodou cena_pujceni ve třídě Vozidlo
#    - metoda __str__ vrací text ve tvaru: "Auto Skoda Fabia, 5 mist, 800 Kc/den"
#
# 2. Vytvořte třídu Dodavka, která dědí od třídy Vozidlo.
#    - konstruktor přijímá navíc parametr nosnost (v kg)
#    - metoda cena_pujceni(pocet_dni): k ceně spočítané metodou cena_pujceni ve třídě
#      Vozidlo se vždy připočítává jednorázový poplatek 500 Kc za úklid
#    - metoda __str__ vrací text ve tvaru: "Dodavka Ford Transit, nosnost 1200 kg, 1500 Kc/den"
#
# Tip: využijte super()
#
# Program spusťte: python zkouska3.py
# Pokud je řešení správné, vypíše se na konci "VSE V PORADKU", jinak program spadne.


class Vozidlo:
    def __init__(self, nazev, cena_za_den):
        self.nazev = nazev
        self.cena_za_den = cena_za_den

    def cena_pujceni(self, pocet_dni):
        return self.cena_za_den * pocet_dni

    def __str__(self):
        return f"Vozidlo {self.nazev}, {self.cena_za_den} Kc/den"


class Auto(Vozidlo):
    def __init__(self, nazev, cena_za_den, pocet_mist):
        super().__init__(nazev, cena_za_den)
        self.pocet_mist = pocet_mist

    def cena_pujceni(self, pocet_dni):
        cena = super().cena_pujceni(pocet_dni)
        if pocet_dni >= 7:
            cena = cena * 0.9
        return cena

    def __str__(self):
        return f"Auto {self.nazev}, {self.pocet_mist} mist, {self.cena_za_den} Kc/den"


class Dodavka(Vozidlo):
    def __init__(self, nazev, cena_za_den, nosnost):
        super().__init__(nazev, cena_za_den)
        self.nosnost = nosnost

    def cena_pujceni(self, pocet_dni):
        cena = super().cena_pujceni(pocet_dni)
        return cena + 500

    def __str__(self):
        return f"Dodavka {self.nazev}, nosnost {self.nosnost} kg, {self.cena_za_den} Kc/den"


if __name__ == "__main__":
    # ---------- test tridy Auto ----------
    auto = Auto("Skoda Fabia", 800, 5)
    print(auto)
    assert isinstance(auto, Vozidlo), "Auto musi dedit od tridy Vozidlo"
    assert auto.nazev == "Skoda Fabia" and auto.cena_za_den == 800, "Spatne atributy Auta"
    assert auto.pocet_mist == 5, "Auto ma mit atribut pocet_mist"
    assert str(auto) == "Auto Skoda Fabia, 5 mist, 800 Kc/den", "Spatny vystup __str__ u Auta"
    print(f"  cena za 3 dny: {auto.cena_pujceni(3)} Kc")
    print(f"  cena za 10 dni: {auto.cena_pujceni(10)} Kc")
    assert auto.cena_pujceni(3) == 2400, "Spatna cena Auta (bez slevy)"
    assert auto.cena_pujceni(6) == 4800, "Spatna cena Auta (bez slevy)"
    assert round(auto.cena_pujceni(7)) == 5040, "Spatna cena Auta (sleva od 7 dni)"
    assert round(auto.cena_pujceni(10)) == 7200, "Spatna cena Auta (sleva od 7 dni)"

    print("Trida Auto je spravne")

    # ---------- test tridy Dodavka ----------
    dodavka = Dodavka("Ford Transit", 1500, 1200)
    print(dodavka)
    assert isinstance(dodavka, Vozidlo), "Dodavka musi dedit od tridy Vozidlo"
    assert dodavka.nazev == "Ford Transit" and dodavka.cena_za_den == 1500, "Spatne atributy Dodavky"
    assert dodavka.nosnost == 1200, "Dodavka ma mit atribut nosnost"
    assert str(dodavka) == "Dodavka Ford Transit, nosnost 1200 kg, 1500 Kc/den", "Spatny vystup __str__ u Dodavky"
    print(f"  cena za 1 den: {dodavka.cena_pujceni(1)} Kc")
    print(f"  cena za 10 dni: {dodavka.cena_pujceni(10)} Kc")
    assert dodavka.cena_pujceni(1) == 2000, "Spatna cena Dodavky"
    assert dodavka.cena_pujceni(10) == 15500, "Spatna cena Dodavky"

    print("Trida Dodavka je spravne")

    # ---------- polymorfismus - vsechna vozidla dohromady ----------
    kolo = Vozidlo("Kolo", 200)
    vozidla = [kolo, auto, dodavka]

    # u vsech vozidel volame stejnou metodu, kazde si cenu spocita po svem
    celkem = 0
    for vozidlo in vozidla:
        cena = vozidlo.cena_pujceni(7)
        print(f"{vozidlo} -> cena za 7 dni: {round(cena)} Kc")
        celkem += cena
    print(f"Celkova cena za vsechna vozidla na 7 dni: {round(celkem)} Kc")
    assert round(celkem) == 1400 + 5040 + 11000, "Spatna celkova cena"

    print("Polymorfismus funguje spravne")

    print("VSE V PORADKU")
