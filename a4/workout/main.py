import requests
from datetime import datetime

api_key = "nix_live_qZm8q5n3GJ702Y4rGDELSMACzsOpsySk"
app_id = "app_2c296a39769e4a42900cedf7"

headers = {
    "Content-Type": "application/json",
    "x-app-id": app_id,
    "x-app-key": api_key
}

entry = input("Tell me what excersize you did today: ")

print(entry)

excersize_endpoint = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
sheet_endpoint = "https://api.sheety.co/48c34fb05dc7bc198a19be630fa91685/myWorkouts1/workouts"

parameters = {
    "query": entry,
}

response = requests.post(url=excersize_endpoint, json=parameters, headers=headers)
result = response.json()

today_date = datetime.now().strftime("%d/%m/%Y")
now_time = datetime.now().strftime("%X")

for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

    sheet_response = requests.post(sheet_endpoint, json=sheet_inputs, auth=("test","test"))

    print(sheet_response.text)
    print("Status:", sheet_response.status_code)
    print("Response:", sheet_response.text)

#leaving in tokens and stuff is on purpose. You can just reuse my creds for testing, and I never intend to use these apis again(google is the  worst i hate them so so so much(yes i know i will have to use google services again i still hate them))
