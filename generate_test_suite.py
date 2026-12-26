# generate_test_suite.py
import os
import zipfile
import docx
from openpyxl import Workbook
from PIL import Image
import piexif

TEST_DIR = "OMEN_FORENSIC_TEST_SUITE"
os.makedirs(TEST_DIR, exist_ok=True)

print("🚀 Generating OMEN Master Test Suite with REAL GPS EXIF Data...")

# 1. 🖼️ GEOLOCATION TEST IMAGE (Real JPEG with Embedded EXIF GPS Tags)
# Coordinates: Lat 17.2798, Lon 81.8541
img = Image.new('RGB', (400, 400), color=(13, 14, 21))

# Construct EXIF GPS dictionary
zeroth_ifd = {piexif.ImageIFD.Make: u"OMEN Camera System", piexif.ImageIFD.Model: u"Phantom Eye 1.0"}
gps_ifd = {
    piexif.GPSIFD.GPSLatitudeRef: 'N',
    piexif.GPSIFD.GPSLatitude: ((17, 1), (16, 1), (47, 1)),
    piexif.GPSIFD.GPSLongitudeRef: 'E',
    piexif.GPSIFD.GPSLongitude: ((81, 1), (51, 1), (14, 1))
}
exif_dict = {"0th": zeroth_ifd, "GPS": gps_ifd}
exif_bytes = piexif.dump(exif_dict)

img.save(os.path.join(TEST_DIR, "sample_gps_photo.jpg"), exif=exif_bytes)

# 2. 🎵 AUDIO TEST FILE
with open(os.path.join(TEST_DIR, "audio_trace.mp3"), "wb") as f:
    f.write(b"ID3\x03\x00\x00\x00\x00\x00\x00TIT2\x00\x00\x00\x0b\x00\x00\x00Test Track")

# 3. 🎥 VIDEO TEST FILE
