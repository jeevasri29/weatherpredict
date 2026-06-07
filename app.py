from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "b833af1fb3c87162473edd3b740a4ec4"


@app.route("/", methods=["GET", "POST"])
def index():

    weather = None

    if request.method == "POST":

        city = request.form["city"]

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        print(data)

        if str(data["cod"]) == "200":

            temp = data["main"]["temp"]

            # AI Weather Suggestion
            if temp > 35:
                suggestion = "☀ It's very hot. Drink more water and wear cotton clothes."

            elif temp > 25:
                suggestion = "🌤 Nice weather. Stay hydrated."

            elif temp > 15:
                suggestion = "🧥 Climate is cool. Light jacket recommended."

            else:
                suggestion = "🥶 It's cold. Wear warm clothes."

            weather = {
                "city": data["name"],
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"],
                "description": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"],
                "suggestion": suggestion
            }

        else:
            print("Error:", data)

    return render_template("index.html", weather=weather)


@app.route("/location")
def location():

    lat = request.args.get("lat")
    lon = request.args.get("lon")

    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    data = response.json()

    print(data)

    if str(data["cod"]) != "200":
        return f"Error: {data}"

    temp = data["main"]["temp"]

    # AI Weather Suggestion
    if temp > 35:
        suggestion = "☀ It's very hot. Drink more water and wear cotton clothes."

    elif temp > 25:
        suggestion = "🌤 Nice weather. Stay hydrated."

    elif temp > 15:
        suggestion = "🧥 Climate is cool. Light jacket recommended."

    else:
        suggestion = "🥶 It's cold. Wear warm clothes."

    weather = {
        "city": data["name"],
        "temp": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind": data["wind"]["speed"],
        "description": data["weather"][0]["description"],
        "icon": data["weather"][0]["icon"],
        "suggestion": suggestion
    }

    return render_template("index.html", weather=weather)


if __name__ == "__main__":
    app.run(debug=True)