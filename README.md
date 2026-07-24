# weather_app
"Python script that fetches and displays weather data using wttr.in API"

# Weather App 

A Python script that fetches real-time weather data for any city using the wttr.in API.

## What it does
- Fetches temperature, feels-like, humidity, wind speed, and sunrise time
- Supports multiple cities in one run
- Built with reusable utility functions

## Demo Output
```
========== Bangalore Weather ===========
Temperature    : 24°C
Feels Like     : 26°C
Humidity       : 80
Description    : Partly Cloudy
Windspeed      : 12Kmph
Sunrise        : 06:05 AM
================================
```

## Tech Used
- Python 3.12
- requests library
- wttr.in API (free, no key needed)

## How to Run

1. Clone the repo
```
git clone https://github.com/chaitrabhat7/weather_app.git
cd weather_app
```

2. Install dependencies
```
pip install requests
```

3. Run the script
```
python weather_using_utils.py
```

## Project Structure
```
weather_app/
├── weather_using_utils.py  # Main script
├── api_utils.py            # Reusable API utility functions
└── .env                    # Not included - no key needed for this project
```

## Environment Variables
No API key needed for this project — wttr.in is completely free and open.