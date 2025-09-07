from opencage.geocoder import OpenCageGeocode

# Your API Key
key = '900e1f57538b432492cb563b5e4daecf'
geocoder = OpenCageGeocode(key)

def get_lat_lng(location_name):
    result = geocoder.geocode(location_name)

    if result and len(result):
        latitude = result[0]['geometry']['lat']
        longitude = result[0]['geometry']['lng']
        return latitude, longitude
    else:
        return None, None

# Example:
location = "Chennai, India"
lat, lng = get_lat_lng(location)
print("Latitude:", lat, "Longitude:", lng)
