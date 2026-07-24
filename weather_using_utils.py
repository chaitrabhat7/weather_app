import requests
import json
import api_utils

from api_utils import flatten_keys, find_key, inspect_api

data=inspect_api(
    "https://wttr.in/Bangalore?format=j1",
    "weather_api_response.json"
)

#print('\n ==========All Keys and Values==============')

keys_values=flatten_keys(data)

with open("api_data.txt","w") as file:
    file.write("\n".join(keys_values))  # write each line
#print(api_utils.__file__) # to be used to check  the api_utils.py path being used by the prog
#ram
