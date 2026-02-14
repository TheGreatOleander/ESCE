
from .base import PluginBase
import hashlib

class HASHPlugin(PluginBase):
    name = "hash"
    def transform(self, data: bytes) -> bytes:
        return hashlib.sha256(data).digest()
