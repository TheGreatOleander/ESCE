
class PluginBase:
    name = "base"
    def transform(self, data: bytes) -> bytes:
        raise NotImplementedError
