import turtle

# Akna seadistamine
aken = turtle.Screen()
aken.title("Lumehelves")
aken.bgcolor("darkblue")

# Kilpkonna seadistamine
kilpkonn = turtle.Turtle()
kilpkonn.color("white")
kilpkonn.speed(0)
kilpkonn.pensize(3)

try:
    with open("käsud.txt", "r", encoding="utf-8") as fail:
        for rida in fail:
            rida = rida.strip()

            if rida == "":
                continue

            osad = rida.split(",")

            käsk = osad[0].lower()
            arv = int(osad[1])

            if käsk == "otse":
                kilpkonn.forward(arv)

            elif käsk == "parem":
                kilpkonn.right(arv)

            elif käsk == "vasak":
                kilpkonn.left(arv)

except FileNotFoundError:
    print("Viga: faili käsud.txt ei leitud.")
    print("Kontrolli, et käsud.txt ja main.py oleksid samas kaustas.")

except ValueError:
    print("Viga: käsud.txt failis peab iga rida olema kujul näiteks otse,100.")

kilpkonn.hideturtle()

aken.mainloop()