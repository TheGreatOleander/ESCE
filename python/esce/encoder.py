
from esce._core import xor_bytes

def encode_bytes(data: bytes, key: int = 42) -> bytes:
    return xor_bytes(data, key)

def decode_bytes(data: bytes, key: int = 42) -> bytes:
    return xor_bytes(data, key)
