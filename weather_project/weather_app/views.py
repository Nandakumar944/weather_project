import requests
from django.shortcuts import render
from django.conf import settings


def weather_view(request):

    weather = None
    error = None

    if request.method == "POST":

        city = request.POST.get("city")

        url = settings.OPENWEATHER_BASE_URL
        API_KEY = settings.API_KEY

        

        params = {
            'q' : city,
            'appid' : API_KEY,
            'units' : 'metric'
        }

        response = requests.get(url=url, params=params)

        if response.status_code == 200:

            data = response.json()

            weather = {
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': round(data['main']['temp'] - 273.15, 2),
                'feels_like': round(data['main']['feels_like'] - 273.15, 2),
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'wind_speed': data['wind']['speed'],
                'icon': data['weather'][0]['icon'],  # Added icon
                'description': data['weather'][0]['description']
            }

        else:
            error = "City not found! Please enter a valid city name."

    return render(
        request,
        'weather.html',
        {
            'weather': weather,
            'error': error
        }
    )