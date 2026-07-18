import requests

API_URL = "https://open.er-api.com/v6/latest/{base}"

def convert_currency(amount, from_currency, to_currency):
    response = requests.get(API_URL.format(base=from_currency.upper()))
    data = response.json()

    if data.get("result") != "success":
        raise ValueError("Could not fetch exchange rates")

    rates = data["rates"]

    if to_currency.upper() not in rates:
        raise ValueError(f"Currency {to_currency.upper()} not supported")

    exchange_rate = rates[to_currency.upper()]
    converted_amount = amount * exchange_rate

    return {
        "amount": amount,
        "from_currency": from_currency.upper(),
        "to_currency": to_currency.upper(),
        "exchange_rate": exchange_rate,
        "converted_amount": round(converted_amount, 2)
    }