# api_utils.py
# Your personal API exploration toolkit
# Import this whenever working with a new API

def find_key(data, search_key, path=""):
    """
    Searches any nested dict/list for a specific key.
    Prints the exact Python path to reach it.
    
    Usage: find_key(data, "temp_C")
    """
    if isinstance(data, dict):
        for key, value in data.items():
            current_path = f'{path}["{key}"]'
            if key == search_key:
                print(f"FOUND: {current_path} = {value}")
            find_key(value, search_key, current_path)
    
    elif isinstance(data, list):
        for i, item in enumerate(data):
            find_key(item, search_key, f"{path}[{i}]")


def flatten_keys(data, path="", results=None):
    if results is None:
        results = []          # collect results here
    
    if isinstance(data, dict):
        for key, value in data.items():
            current_path = f'{path}["{key}"]'
            if not isinstance(value, (dict, list)):
                line = f"{current_path} = {value}"
               # print(line)           # still prints to screen
                results.append(line)  # AND saves to list
            flatten_keys(value, current_path, results)
    
    elif isinstance(data, list):
        for i, item in enumerate(data):
            flatten_keys(item, f"{path}[{i}]", results)
    
    return results    # ← now returns something!


def inspect_api(url, filename):
    """
    Call any API and save response to JSON file for inspection.
    Use this whenever working with a new API.
    
    Usage: data = inspect_api("https://api.example.com", "response.json")
    """
    import requests
    import json
    from datetime import datetime
    
    response = requests.get(url)
    data = response.json()
    
    output = {
        "url": url,
        "status_code": response.status_code,
        "timestamp": str(datetime.now()),
        "response": data
    }
    
    with open(filename, "w") as file:
        json.dump(output, file, indent=4)
    
    print(f"Status: {response.status_code}")
    print(f"Response saved to {filename}")
    
    return data