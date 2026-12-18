def leia_aeg(sihtkoht, transport):
    ajad = {
        "töö": 40,
        "trenn": 30,
        "pood": 20
    }

    kordajad = {
        "auto": 1,
        "buss": 1.5,
        "ratas": 2.5
    }

    aeg = ajad[sihtkoht] * kordajad[transport]
    return int(aeg)


sihtkoht = input(
    "Sisesta sihtkoht (töö, trenn, pood): "
).lower()

transport = input(
    "Sisesta transpordivahend (ratas, buss, auto): "
).lower()

if sihtkoht in ["töö", "trenn", "pood"] and transport in [
    "ratas", "buss", "auto"
]:
    aeg = leia_aeg(sihtkoht, transport)
    print(f"Ada jõuab kohale {aeg} minutiga.")
else:
    print("Vale sihtkoht või transpordivahend.")