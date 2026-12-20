import os
import argparse
import requests
from dotenv import load_dotenv


def get_conversion_rates(api_key, base_currency):
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{base_currency}"
    response = requests.get(url)
    response.raise_for_status()
    conversion_rates = response.json()["conversion_rates"]
    return conversion_rates


def convert_amount(conversion_rates, target_currency, amount):
    target_rate = conversion_rates[target_currency]
    print("курс конвертируемой валюты:", target_rate)
    return target_rate * amount


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    parser = argparse.ArgumentParser(description="Конвертор валют")
    parser.add_argument("--base", help="Введите код базовой валюты (например RUB): ", default="RUB")
    parser.add_argument("--target", help="Введите код целевой валюты (например, USD): ", default="USD")
    parser.add_argument("--amount", help="Введите сумму которую хотите сконвертировать: ", type=float, default=1000)
    args = parser.parse_args()
    try:
        conversion_rates = get_conversion_rates(api_key, args.base)
        print("Конвертированная сумма: ",convert_amount(conversion_rates, args.target, args.amount))
    except requests.exceptions.HTTPError:
        print("Проверьте введенные данные")


if __name__ == "__main__":
    main()