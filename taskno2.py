import requests


url = "https://v2.jokeapi.dev/joke/Any"

try:
    response = requests.get(url)
    data = response.json()

    if data["type"] == "single":
        print("Joke:", data["joke"])
    else:
        print("Setup:", data["setup"])
        print("Delivery:", data["delivery"])

except Exception as e:
    print("Error:", e)
