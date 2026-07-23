import requests
import json
import os
from datetime import datetime

latest_data = None
FILE_NAME = "data.json"


# -----------------------------
# Current Weather
# -----------------------------
def weather():
    global latest_data

    city = input("Enter city name: ").strip()

    try:
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()

        current = data["current_condition"][0]

        temperature = current["temp_C"]
        humidity = current["humidity"]
        wind_speed = current["windspeedKmph"]
        condition = current["weatherDesc"][0]["value"]

        fetched_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        print("\n------ Weather Report ------")
        print("City:", city.title())
        print("Temperature:", temperature + "°C")
        print("Humidity:", humidity + "%")
        print("Wind Speed:", wind_speed + " km/h")
        print("Condition:", condition)
        print("Fetched At:", fetched_time)
        print("----------------------------")

        latest_data = {
            "type": "weather",
            "city": city.title(),
            "temperature": temperature,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "condition": condition,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    except Exception as e:
        print("Error fetching weather:", e)


# -----------------------------
# Currency Exchange
# -----------------------------
def currency():
    global latest_data

    base = input("Base Currency: ").upper()
    target = input("Target Currency: ").upper()

    try:
        url = f"https://open.er-api.com/v6/latest/{base}"
        response = requests.get(url)
        data = response.json()

        if target not in data["rates"]:
            print("Invalid target currency.")
            return

        rate = data["rates"][target]

        fetched_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        print(f"\n1 {base} = {rate} {target}")
        print("Fetched At:", fetched_time)

        latest_data = {
            "type": "currency",
            "base": base,
            "target": target,
            "rate": rate,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    except Exception as e:
        print("Error fetching currency:", e)


# -----------------------------
# Save JSON
# -----------------------------
def save_json():
    global latest_data

    if latest_data is None:
        print("No data available to save.")
        return

    try:
        with open(FILE_NAME, "w") as file:
            json.dump(latest_data, file, indent=4)

        print("Data saved successfully!")

    except Exception as e:
        print("Error saving file:", e)


# -----------------------------
# View JSON
# -----------------------------
def view_json():

    if not os.path.exists(FILE_NAME):
        print("No saved data found.")
        return

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        print("\n------ Last Saved Data ------")

        if data["type"] == "weather":
            print("Type: Weather")
            print("City:", data["city"])
            print("Temperature:", str(data["temperature"]) + "°C")
            print("Humidity:", str(data["humidity"]) + "%")
            print("Wind Speed:", str(data["wind_speed"]) + " km/h")
            print("Condition:", data["condition"])
            print("Saved Time:", data["time"])

        elif data["type"] == "currency":
            print("Type: Currency")
            print("Base:", data["base"])
            print("Target:", data["target"])
            print("Rate:", data["rate"])
            print("Saved Time:", data["time"])

        print("------------------------------")

    except Exception as e:
        print("Error reading file:", e)


# -----------------------------
# Main Menu
# -----------------------------
def main_menu():

    while True:

        print("\n========== Data Fetcher ==========")
        print("1. Current Weather")
        print("2. Currency Exchange Rate")
        print("3. Save Result to JSON File")
        print("4. View Previous Saved Data")
        print("5. Exit")
        print("==================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            weather()

        elif choice == "2":
            currency()

        elif choice == "3":
            save_json()

        elif choice == "4":
            view_json()

        elif choice == "5":
            print("Thank you for using Data Fetcher.")
            break

        else:
            print("Invalid choice. Please try again.")


# -----------------------------
# Program Starts Here
# -----------------------------
if __name__ == "__main__":
    main_menu()