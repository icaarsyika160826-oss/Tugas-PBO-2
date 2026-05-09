import hashlib
from hash_algorithm import HashAlgorithm


class SHA256Hash(HashAlgorithm):

    def hash(self, text: str) -> str:
        return hashlib.sha256(text.encode()).hexdigest()