# hashing/hash_engine.py
import hashlib

class HashEngine:
    @staticmethod
    def generate_hashes(file_path):
        """Generates MD5, SHA1, and SHA256 hashes for cryptographic identity verification."""
        md5 = hashlib.md5()
        sha256 = hashlib.sha256()
        
        try:
            with open(file_path, "rb") as f:
                while chunk := f.read(8192):
                    md5.update(chunk)
                    sha256.update(chunk)
            return {
                "md5": md5.hexdigest(),
                "sha256": sha256.hexdigest()
            }
        except Exception:
            return {"md5": "ERROR", "sha256": "ERROR"}