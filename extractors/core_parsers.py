# extractors/core_parsers.py
import os
import datetime
import hashlib
from PIL import Image
import exifread
import PyPDF2
import docx
import mutagen

class Extractors:
    # Known Forensic Magic Byte Signatures
    MAGIC_SIGNATURES = {
        b"\xFF\xD8\xFF": ".jpg",
        b"\x89PNG\r\n\x1a\n": ".png",
        b"%PDF": ".pdf",
        b"PK\x03\x04": ".docx / .zip",
        b"\x4F\x67\x67\x53": ".ogg",
        b"ID3": ".mp3",
        b"\x00\x00\x00\x18ftyp": ".mp4",
        b"\x00\x00\x00\x20ftyp": ".mp4",
        b"MZ": ".exe / .dll (WARNING: EXECUTABLE BINARY!)",
    }

    @staticmethod
    def detect_magic_bytes(file_path, reported_ext):
        """Inspects raw magic header bytes to catch extension spoofing attempts."""
        try:
            with open(file_path, "rb") as f:
                header = f.read(16)
            
            detected_type = "UNKNOWN / UNREGISTERED BINARY"
            spoofed = False

            for sig, expected_type in Extractors.MAGIC_SIGNATURES.items():
                if header.startswith(sig):
                    detected_type = expected_type
                    # Check if actual extension matches detected magic bytes
                    if reported_ext.lower() not in expected_type.lower():
                        spoofed = True
                    break

            return detected_type, spoofed
        except Exception:
            return "ERR_MAGIC_READ_FAILED", False

    @staticmethod
    def calculate_hashes(file_path):
        md5 = hashlib.md5()
        sha256 = hashlib.sha256()
        try:
            with open(file_path, "rb") as f:
                while chunk := f.read(8192):
                    md5.update(chunk)
                    sha256.update(chunk)
            return md5.hexdigest(), sha256.hexdigest()
        except Exception:
            return "ERR_HASH_FAILED", "ERR_HASH_FAILED"

    @staticmethod
    def _convert_to_degrees(value):
        try:
            d = float(value[0].num) / float(value[0].den)
            m = float(value[1].num) / float(value[1].den)
            s = float(value[2].num) / float(value[2].den)
            return d + (m / 60.0) + (s / 3600.0)
        except Exception:
            return None

    @staticmethod
    def parse_file(file_path):
        if not os.path.exists(file_path):
            return None

        filename = os.path.basename(file_path)
        directory = os.path.dirname(file_path)
        ext = os.path.splitext(filename)[1].lower()
        size_bytes = os.path.getsize(file_path)
        
        md5_hash, sha256_hash = Extractors.calculate_hashes(file_path)
        detected_magic, is_spoofed = Extractors.detect_magic_bytes(file_path, ext)

        # 1. CORE FORENSIC TELEMETRY
        props = [
            ("File Name", filename),
            ("Directory Path", directory),
            ("Reported Extension", ext.upper()),
            ("Magic Bytes Type", detected_magic),
            ("SPOOF ALERT STATUS", "🚨 EXTENSION SPOOFING DETECTED!" if is_spoofed else "✔ Genuine Match"),
            ("File Size Bytes", f"{size_bytes:,} bytes"),
            ("MD5 Hash Signature", md5_hash),
            ("SHA-256 Hash Signature", sha256_hash),
            ("System Access Time", datetime.datetime.fromtimestamp(os.path.getatime(file_path)).strftime('%Y-%m-%d %H:%M:%S')),
            ("System Modification Time", datetime.datetime.fromtimestamp(os.path.getmtime(file_path)).strftime('%Y-%m-%d %H:%M:%S')),
            ("System Creation Time", datetime.datetime.fromtimestamp(os.path.getctime(file_path)).strftime('%Y-%m-%d %H:%M:%S')),
        ]

        # 2. IMAGE EXIF & GPS GEOLOCATION EXTRACTOR
        if ext in ['.jpg', '.jpeg', '.png', '.tiff']:
            try:
                with Image.open(file_path) as img:
                    props.append(("Image Resolution", f"{img.width} x {img.height} pixels"))
                    props.append(("Color Mode", img.mode))

                with open(file_path, 'rb') as f:
                    tags = exifread.process_file(f, details=True)
                    if tags:
                        for tag, val in tags.items():
                            if tag not in ['JPEGThumbnail', 'TIFFThumbnail']:
                                clean_tag = tag.replace('EXIF ', '').replace('Image ', '')
                                props.append((f"EXIF: {clean_tag}", str(val)))

                        if 'GPS GPSLatitude' in tags and 'GPS GPSLongitude' in tags:
                            lat = Extractors._convert_to_degrees(tags['GPS GPSLatitude'].values)
                            lon = Extractors._convert_to_degrees(tags['GPS GPSLongitude'].values)
                            lat_ref = tags.get('GPS GPSLatitudeRef', 'N').values
                            lon_ref = tags.get('GPS GPSLongitudeRef', 'E').values
                            
                            if lat and lon:
                                if lat_ref != 'N': lat = -lat
                                if lon_ref != 'E': lon = -lon
                                props.append(("GPS Latitude", str(lat)))
                                props.append(("GPS Longitude", str(lon)))
                                props.append(("Google Maps Link", f"https://maps.google.com/?q={lat},{lon}"))
            except Exception as e:
                props.append(("EXIF Reading Warning", str(e)))

        # 3. PDF DOCUMENT EXTRACTOR
        elif ext == '.pdf':
            try:
                with open(file_path, 'rb') as f:
                    reader = PyPDF2.PdfReader(f)
                    props.append(("PDF Page Count", str(len(reader.pages))))
                    info = reader.metadata
                    if info:
                        for k, v in info.items():
                            props.append((f"PDF Meta: {k.lstrip('/')}", str(v)))
            except Exception as e:
                props.append(("PDF Read Error", str(e)))

        # 4. WORD DOCUMENT EXTRACTOR (.docx)
        elif ext == '.docx':
            try:
                doc = docx.Document(file_path)
                cp = doc.core_properties
                props.append(("Author / Creator", cp.author or "Unspecified"))
                props.append(("Last Saved By", cp.last_modified_by or "Unspecified"))
                props.append(("Created Timestamp", str(cp.created) if cp.created else "Unspecified"))
            except Exception as e:
                props.append(("DOCX Read Error", str(e)))

        return {
            "name": filename,
            "dir": directory,
            "path": file_path,
            "properties": props
        }