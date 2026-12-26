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
