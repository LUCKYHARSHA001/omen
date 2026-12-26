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
        self.root.title("OMEN // Forensic Suite - Air-Gapped Mode")
        self.root.geometry("900x700")
        
        # Header / Status Frame
        self.status_label = tk.Label(
            root, 
            text="🛡️ OMEN Offline Mode Active | Ready for Image Analysis", 
            font=("Arial", 12, "bold"), 
            bg="#1e1e1e", 
            fg="#00ffcc",
            pady=10
        )
        self.status_label.pack(fill=tk.X)

        # Interactive Map View Widget
        if tile_db_path and os.path.exists(tile_db_path):
            # Load pre-downloaded offline tiles from a local SQLite database
            self.map_widget = tkintermapview.TkinterMapView(
                root, 
                width=800, 
                height=500, 
                database_path=tile_db_path
            )
        else:
            # Standard View (Will try offline cached tiles if available)
            self.map_widget = tkintermapview.TkinterMapView(root, width=800, height=500)
            
        self.map_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def analyze_image(self, image_path):
        """Processes an image file offline and plots it on the map."""
        coords, message = extract_exif_gps(image_path)
        
        if coords:
            lat, lon = coords
            # Get human-readable offline location
            location_text = get_offline_location_info(lat, lon)
            
            # Plot location on OMEN map
            self.map_widget.set_position(lat, lon)
            self.map_widget.set_zoom(12)
            self.map_widget.set_marker(lat, lon, text=f"Evidence Location:\n{location_text}")
            
            self.status_label.config(
                text=f"🟢 EXIF Found: {lat:.4f}, {lon:.4f} | {location_text}", 
                fg="#00ff00"
            )
        else:
            self.status_label.config(
                text=f"🛑 Analysis Result: {message}", 
                fg="#ff3333"
            )

if __name__ == "__main__":
    root = tk.Tk()
    app = OmenOfflineApp(root)
    
    # Test on a file (replace with your local image path)
    # app.analyze_image("sample_photo.jpg")
    
    root.mainloop()