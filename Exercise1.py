import requests
import json

url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

data = {
    "UCID": "tkt",
    "first_name": "Tina",
    "last_name": "Thai",
    "github_username": "tinat10",
    "discord_username": "kieu.thi",
    "favorite_cartoon": "wa wa wubzy",
    "favorite_language": "java",
    "movie_or_game_or_book": "Whiplash",
    "section": "101"   
}

try:
    # POST request
    response = requests.post(url, headers={"Content-Type": "application/json"}, data=json.dumps(data))
    print("\nPOST Request:")
    print("Status Code:", response.status_code)

    if response.ok:  
        print("Response Body:", response.json())
    else:
        print("Error:", response.text)

    # GET request
    get_url = f"{url}?UCID={data['UCID']}&section={data['section']}"
    get_response = requests.get(get_url)

    print("\nGET Request:")
    print("Status Code:", get_response.status_code)

    if get_response.ok:
        print("Response Body:", get_response.json())
    else:
        print("Error:", get_response.text)

except requests.exceptions.RequestException as e:
    print("A network error occurred:", e)
except json.JSONDecodeError:
    print("Failed to parse JSON response.")
