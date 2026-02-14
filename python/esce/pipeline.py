
from .plugin_loader import load_plugins
from .config import DEFAULT_PIPELINE

class Pipeline:
    def __init__(self, plugin_order=None):
        self.plugin_order = plugin_order or DEFAULT_PIPELINE
        self.plugins = load_plugins(self.plugin_order)

    def process(self, data: bytes):
        for plugin in self.plugins:
            data = plugin.transform(data)
        return data
