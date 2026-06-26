import random
import tkinter as tk

root = tk.Tk()
root.geometry("700x700")
root.title("CS2 Case Simulator")

pola_czerwone = [
    "AK-47 Inheritance",
    "AWP Chrome Cannon",
]

pola_rozowe = [
    "USP-S Jawbreaker",
    "Zeus x27 Olympus",
    "M4A1-S Black Lotus",
]

pola_fioletowe = [
    "Glock-18 Block-18",
    "M4A4 Etch Lord",
    "Five-SeveN Hybrid",
    "MP7 Just Smile",
    "Sawed-Off Analog Input"
]

pola_niebieskie = [
    "Dual Berettas Hideout",
    "MAC-10 Light Box",
    "Nova Dark Sigil",
    "SSG 08 Dezastre",
    "Tec-9 Slag",
    "UMP-45 Motorized",
    "XM1014 Irezumi"
]

pola_zlote = [
    "★ Kukri Knife Fade",
    "★ Kukri Knife Slaughter",
    "★ Kukri Knife Case Hardened",
    "★ Kukri Knife Crimson Web",
    "★ Kukri Knife Blue Steel"
]

ceny_skinow = {
    "AK-47 Inheritance": 300,
    "AWP Chrome Cannon": 250,

    "USP-S Jawbreaker": 80,
    "Zeus x27 Olympus": 50,
    "M4A1-S Black Lotus": 100,

    "Glock-18 Block-18": 20,
    "M4A4 Etch Lord": 15,
    "Five-SeveN Hybrid": 10,
    "MP7 Just Smile": 8,
    "Sawed-Off Analog Input": 12,

    "Dual Berettas Hideout": 1,
    "MAC-10 Light Box": 1,
    "Nova Dark Sigil": 0.8,
    "SSG 08 Dezastre": 1.2,
    "Tec-9 Slag": 1,
    "UMP-45 Motorized": 1.5,
    "XM1014 Irezumi": 0.7,

    "★ Kukri Knife Fade": 2500,
    "★ Kukri Knife Slaughter": 1800,
    "★ Kukri Knife Case Hardened": 1200,
    "★ Kukri Knife Crimson Web": 1500,
    "★ Kukri Knife Blue Steel": 1000,
}

klucze = 0
pieniadze = 200
cena_klucza = 10

historia_dropow = []

konto = tk.Label(
    root,
    text=f"Stan konta: {pieniadze:.2f} zł | Klucze: {klucze}",
    font=("Arial", 14)
)
konto.pack(pady=10)

wynik = tk.Label(root, text="", font=("Arial", 16))
wynik.pack(pady=20)


def kup_klucz():
    global pieniadze, klucze

    if pieniadze >= cena_klucza:
        pieniadze -= cena_klucza
        klucze += 1

        konto.config(
            text=f"Stan konta: {pieniadze:.2f} zł | Klucze: {klucze}"
        )
    else:
        wynik.config(text="Za mało pieniędzy!")


def losuj():
    global klucze, pieniadze

    if klucze <= 0:
        wynik.config(text="Brak kluczy!")
        return

    klucze -= 1

    liczba = random.random() * 100

    if liczba < 0.26:
        skin = random.choice(pola_zlote)

    elif liczba < 0.90:
        skin = random.choice(pola_czerwone)

    elif liczba < 4.10:
        skin = random.choice(pola_rozowe)

    elif liczba < 20.08:
        skin = random.choice(pola_fioletowe)

    else:
        skin = random.choice(pola_niebieskie)

    cena_skina = ceny_skinow[skin]
    pieniadze += cena_skina

    historia_dropow.append(
        f"{skin} (+{cena_skina} zł)"
    )

    wynik.config(
        text=f"Wylosowano:\n{skin}\n\nSprzedano za: {cena_skina} zł"
    )

    konto.config(
        text=f"Stan konta: {pieniadze:.2f} zł | Klucze: {klucze}"
    )

    historia.config(
        text="\n".join(historia_dropow[-20:])
    )


przycisk_kup = tk.Button(
    root,
    text="Kup klucz (10 zł)",
    command=kup_klucz,
    width=20
)
przycisk_kup.pack(pady=5)

przycisk_losuj = tk.Button(
    root,
    text="Otwórz skrzynkę",
    command=losuj,
    width=20
)
przycisk_losuj.pack(pady=5)

historia = tk.Label(
    root,
    text="",
    font=("Arial", 10),
    wraplength=650,
    justify="left"
)
historia.pack(pady=20)

root.mainloop()