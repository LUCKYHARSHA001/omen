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

