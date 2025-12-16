from geopy.geocoders import Nominatim

def get_lat_lon(location_name):
    # Initialisation du géocodeur
    geolocator = Nominatim(user_agent="Ahmedabdoulkarim682@gmail.com")
    
    try:
        # Géocodage du lieu
        location = geolocator.geocode(location_name)
        
        if location:
            return location.latitude, location.longitude
        else:
            print("Lieu non trouvé.")
            return None, None
    except Exception as e:
        print(f"Erreur : {e}")
        return None, None

# Exemple d'utilisation
location_name = " Carrefour école de police, cocody"
latitude, longitude = get_lat_lon(location_name)

if latitude and longitude:
    print(f"La latitude de {location_name} est {latitude} et la longitude est {longitude}")



