
from .base import PluginBase
import hmac
import hashlib

SECRET = b"esce-secret"

class HMACPlugin(PluginBase):
    name = "hmac"
    def transform(self, data: bytes) -> bytes:
        return hmac.new(SECRET, data, hashlib.sha256).digest()
