import os
import exifread
import reverse_geocoder as rg
import tkinter as tk
import tkintermapview

def convert_to_degrees(value):
    """Utility function to convert EXIF GPS DMS (Degrees, Minutes, Seconds) to Decimal Degrees."""
    d = float(value.values[0].num) / float(value.values[0].den)
    m = float(value.values[1].num) / float(value.values[1].den)
    s = float(value.values[2].num) / float(value.values[2].den)
    return d + (m / 60.0) + (s / 3600.0)

def extract_exif_gps(image_path):
    """
    100% Offline EXIF GPS Parser
    Extracts raw latitude and longitude from image bytes.
    """
    if not os.path.exists(image_path):
        return None, "File does not exist."

    with open(image_path, 'rb') as f:
        tags = exifread.process_file(f)

    gps_latitude = tags.get('GPS GPSLatitude')
    gps_latitude_ref = tags.get('GPS GPSLatitudeRef')
    gps_longitude = tags.get('GPS GPSLongitude')
    gps_longitude_ref = tags.get('GPS GPSLongitudeRef')

    if gps_latitude and gps_latitude_ref and gps_longitude and gps_longitude_ref:
        lat = convert_to_degrees(gps_latitude)
        if gps_latitude_ref.values[0] != 'N':
            lat = -lat

        lon = convert_to_degrees(gps_longitude)
        if gps_longitude_ref.values[0] != 'E':
            lon = -lon

        return (lat, lon), "GPS Metadata Extracted Successfully!"
    else:
        return None, "EXIF GPS metadata stripped or not found."

def get_offline_location_info(lat, lon):
    """
    100% Offline Reverse Geocoding
    Translates coordinates into City, Region, and Country without an internet connection.
    """
    # reverse_geocoder uses an offline local KD-Tree database
    result = rg.search((lat, lon))[0]
    
    city = result.get('name', 'Unknown City')
    region = result.get('admin1', 'Unknown Region')
    country = result.get('cc', 'Unknown Country')
    
    return f"{city}, {region} ({country})"

# --- GUI IMPLEMENTATION ---
class OmenOfflineApp:
    def __init__(self, root, tile_db_path=None):
        self.root = root
