def arvuta_herned(pikkus, peenarde_arv, herneid_pakis):
    herneid_ühel_peenral = (pikkus // 5) * 2
    herneid_kokku = herneid_ühel_peenral * peenarde_arv
    pakkide_arv = herneid_kokku / herneid_pakis

    return int(herneid_kokku), round(pakkide_arv, 2)


pikkus = int(input("Mis on ühe peenra pikkus cm? "))
peenarde_arv = int(input("Mitu peenart on? "))
herneid_pakis = int(input("Kui palju herneid on pakis? "))

herned, pakid = arvuta_herned(
    pikkus,
    peenarde_arv,
    herneid_pakis
)

print(
    f"{peenarde_arv}-le {pikkus} cm pikkusele "
    f"peenrale kulub {herned} hernest."
)

print(f"Selle jaoks on vaja {pakid} pakki herneid.")