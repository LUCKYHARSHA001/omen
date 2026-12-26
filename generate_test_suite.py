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
with open(os.path.join(TEST_DIR, "surveillance_clip.mp4"), "wb") as f:
    f.write(b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp41isom")

# 4. 📄 PDF DOCUMENT
with open(os.path.join(TEST_DIR, "investigation_report.pdf"), "w", encoding="utf-8") as f:
    f.write("%PDF-1.4\n1 0 obj<< /Title (DFIR Report) /Author (M.Mahendra Dhoni) >> endobj")

# 5. 📝 WORD DOCUMENT
doc = docx.Document()
doc.core_properties.author = "M.Mahendra Dhoni"
doc.add_heading("Forensic Evidence Brief", level=1)
doc.add_paragraph("This is a test Word document generated for OMEN testing.")
doc.save(os.path.join(TEST_DIR, "evidence_brief.docx"))

# 6. 📊 EXCEL SPREADSHEET
wb = Workbook()
ws = wb.active
ws['A1'] = "Specimen ID"
ws['B1'] = "Hash Match"
ws['A2'] = "SPEC-001"
ws['B2'] = "MATCHED"
wb.save(os.path.join(TEST_DIR, "evidence_matrix.xlsx"))

# 7. 📦 ZIP ARCHIVE
with zipfile.ZipFile(os.path.join(TEST_DIR, "evidence_vault.zip"), "w") as zf:
    zf.writestr("read_me.txt", "Archive payload test for OMEN scanner.")

# 8. 🚨 MAGIC BYTE SPOOFING TEST: Executable disguised as PNG
with open(os.path.join(TEST_DIR, "spoofed_malware.png"), "wb") as f:
    f.write(b"MZ\x90\x00\x03\x00\x00\x00\x04\x00\x00\x00\xFF\xFF\x00\x00BINARY EXECUTABLE SPOOF TEST")

# 9. 🚨 MAGIC BYTE SPOOFING TEST: PDF disguised as JPG
with open(os.path.join(TEST_DIR, "disguised_doc.jpg"), "wb") as f:
    f.write(b"%PDF-1.4\nDisguised PDF document.")

print("✅ Master Test Suite folder created successfully with REAL GPS EXIF!")