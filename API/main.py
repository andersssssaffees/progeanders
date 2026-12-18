import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date, timedelta


def get_data(url, params=None):
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Päringu viga:", error)
        return None


# Viimased 30 päeva
end_date = date.today()
start_date = end_date - timedelta(days=30)


# CoinGecko API: Bitcoini hind dollarites
crypto_url = (
    "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
)

crypto_params = {
    "vs_currency": "usd",
    "days": "30",
    "interval": "daily"
}

crypto_data = get_data(crypto_url, crypto_params)

if crypto_data is None:
    exit()

crypto_rows = []

for timestamp, price in crypto_data["prices"]:
    crypto_rows.append({
        "date": pd.to_datetime(timestamp, unit="ms").date(),
        "bitcoin_usd": price
    })

crypto = pd.DataFrame(crypto_rows)


# Frankfurter API: EUR/USD kursid
frankfurter_url = (
    f"https://api.frankfurter.dev/v1/"
    f"{start_date}..{end_date}"
)

frankfurter_params = {
    "base": "EUR",
    "symbols": "USD"
}

currency_data = get_data(
    frankfurter_url,
    frankfurter_params
)

if currency_data is None:
    exit()

currency_rows = []

for day, rates in currency_data["rates"].items():
    if "USD" in rates:
        currency_rows.append({
            "date": pd.to_datetime(day).date(),
            "eur_usd": rates["USD"]
        })

currency = pd.DataFrame(currency_rows)


# Andmete ühendamine kuupäeva järgi
data = pd.merge(
    crypto,
    currency,
    on="date",
    how="inner"
)

# Puuduvate väärtuste eemaldamine
data = data.dropna()

# Bitcoini hind eurodes
data["bitcoin_eur"] = (
    data["bitcoin_usd"] / data["eur_usd"]
)

# Hinnamuutuse arvutamine protsentides
data["usd_change"] = (
    data["bitcoin_usd"].pct_change() * 100
)

data["eur_change"] = (
    data["bitcoin_eur"].pct_change() * 100
)

data = data.dropna()

# Salvestame andmed
data.to_csv("data.csv", index=False)

# Analüüs
usd_change = (
    (data.iloc[-1]["bitcoin_usd"] -
     data.iloc[0]["bitcoin_usd"])
    / data.iloc[0]["bitcoin_usd"]
) * 100

eur_change = (
    (data.iloc[-1]["bitcoin_eur"] -
     data.iloc[0]["bitcoin_eur"])
    / data.iloc[0]["bitcoin_eur"]
) * 100

average_usd_change = data["usd_change"].mean()
average_eur_change = data["eur_change"].mean()

highest_usd = data.loc[data["bitcoin_usd"].idxmax()]
lowest_usd = data.loc[data["bitcoin_usd"].idxmin()]

highest_eur = data.loc[data["bitcoin_eur"].idxmax()]
lowest_eur = data.loc[data["bitcoin_eur"].idxmin()]

print("BITCOINI HINNAMUUTUS")
print("---------------------")

print(f"Bitcoini muutus dollarites: {usd_change:.2f}%")
print(f"Bitcoini muutus eurodes: {eur_change:.2f}%")

print(f"Keskmine päevane muutus dollarites: "
      f"{average_usd_change:.2f}%")

print(f"Keskmine päevane muutus eurodes: "
      f"{average_eur_change:.2f}%")

print(
    f"\nKõrgeim hind dollarites: "
    f"{highest_usd['bitcoin_usd']:.2f} USD"
)

print(
    f"Madalaim hind dollarites: "
    f"{lowest_usd['bitcoin_usd']:.2f} USD"
)

print(
    f"Kõrgeim hind eurodes: "
    f"{highest_eur['bitcoin_eur']:.2f} EUR"
)

print(
    f"Madalaim hind eurodes: "
    f"{lowest_eur['bitcoin_eur']:.2f} EUR"
)


# Diagramm 1
plt.figure(figsize=(10, 5))

plt.plot(
    data["date"],
    data["bitcoin_usd"],
    label="Bitcoin USD"
)

plt.plot(
    data["date"],
    data["bitcoin_eur"],
    label="Bitcoin EUR"
)

plt.title("Bitcoini hind eurodes ja dollarites")
plt.xlabel("Kuupäev")
plt.ylabel("Hind")
plt.legend()
plt.xticks(rotation=45)
plt.grid()
plt.tight_layout()
plt.savefig("diagram1.png")
plt.close()


# Diagramm 2
plt.figure(figsize=(10, 5))

plt.plot(
    data["date"],
    data["usd_change"],
    label="Muutus dollarites"
)

plt.plot(
    data["date"],
    data["eur_change"],
    label="Muutus eurodes"
)

plt.title("Bitcoini päevase hinnamuutuse võrdlus")
plt.xlabel("Kuupäev")
plt.ylabel("Muutus protsentides")
plt.legend()
plt.xticks(rotation=45)
plt.grid()
plt.tight_layout()
plt.savefig("diagram2.png")
plt.close()

print("\nFailid on loodud:")
print("data.csv")
print("diagram1.png")
print("diagram2.png")