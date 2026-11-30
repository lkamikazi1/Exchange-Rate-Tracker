#!/usr/bin/env bash
import requests

API_URL = "https://open.er-api.com/v6/latest/{}"
saved_rates = {} 


def fetch_rates(base):
     base = base.strip().upper()

     if base in saved_rates:
        return saved_rates[base]
     try:
        response = requests.get(API_URL.format(base), timeout=5)
        response.raise_for_status()
        data = response.json()
     except requests.exceptions.ConnectionError:
        print("Error: no internet connection.")
        return None
     except requests.exceptions.Timeout:
        print("Error: the API took too long to respond.")
        return None
     except requests.exceptions.HTTPError:
        print("Error: the API returned an error.")
        return None
     except ValueError:
        print("Error: the API sent an invalid response.")
        return None

     if data.get("result") != "success":
        print("Error: unknown currency.")
        return None

     rates = data["rates"]
     saved_rates[base] = rates
     return rates


def ask_number(question):
     while True:
        text = input(question)
        try:
            return float(text)
        except ValueError:
            print("Please type a number.")


def print_rates(rate_list, base):
     if len(rate_list) == 0:
        print("No results.")
        return

     print("\nRates for 1 {}:".format(base))
     count = 0
     for pair in rate_list:
        code = pair[0]
        rate = pair[1]
        print("  {}  {:.4f}".format(code, rate))
        count = count + 1
        if count == 20:
            print("  ... and more".format(len(rate_list) - 20))
            break


def convert(rates, base):
     amount = ask_number("Amount in: ".format(base))
     target = input("Convert to: ").strip().upper()

     if target not in rates:
        print("Unknown currency code: ".format(target))
        return

     result = amount * rates[target]
     print("{} {} = {:.2f} {}".format(amount, base, result, target))


def list_all(rates, base):
     rate_list = sorted(rates.items())
     print_rates(rate_list, base)


def search(rates, base):
     text = input("Search for currency code: ").strip().upper()
     if text == "":
        print("Please type something to search for.")
        return

     found = []
     for code in rates:
        if text in code:
            found.append((code, rates[code]))

     print_rates(found, base)


def sort_rates(rates, base):
     print("Sort by:")
     print("  1. Code (A to Z)")
     print("  2. Rate (ascending)")
     print("  3. Rate (descending)")
     choice = input("Choose: ").strip()

     if choice == "1":
        rate_list = sorted(rates.items())
     elif choice == "2" or choice == "3":
         flipped = []
         for code in rates:
            flipped.append((rates[code], code))
         flipped.sort()
         if choice == "3":
            flipped.reverse()

         rate_list = []
         for pair in flipped:
            rate_list.append((pair[1], pair[0]))
     else:
        print("Invalid choice.")
        return

     print_rates(rate_list, base)


def choose_base():
     while True:
        base = input("Base currency: ").strip().upper()
        rates = fetch_rates(base)
        if rates is not None:
            return base, rates
        print("Please try again.")


def main():
     base, rates = choose_base()

     while True:
        print("\nBase currency: {}".format(base))
        print("1. Convert an amount")
        print("2. List all rates")
        print("3. Search by code")
        print("4. Sort rates")
        print("5. Change base currency")
        print("0. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            convert(rates, base)
        elif choice == "2":
            list_all(rates, base)
        elif choice == "3":
            search(rates, base)
        elif choice == "4":
            sort_rates(rates, base)
        elif choice == "5":
            base, rates = choose_base()
        elif choice == "0":
            print("Done.")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()
