import requests

def get_ip_coordinates():
    # Use an API service to get location data based on your public IP address
    response = requests.get('http://ip-api.com/json/')
    
    if response.status_code == 200:
        data = response.json()
        latitude = data['lat']
        longitude = data['lon']
        print(f"Latitude: {latitude}, Longitude: {longitude}")
    else:
        print("Unable to fetch location data.")

get_ip_coordinates()
