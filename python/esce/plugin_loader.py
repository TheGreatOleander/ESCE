
import importlib
from .plugins.base import PluginBase

def load_plugins(plugin_names):
    plugins = []
    for name in plugin_names:
        module = importlib.import_module(f"esce.plugins.{name}_plugin")
        for attr in dir(module):
            obj = getattr(module, attr)
            if isinstance(obj, type) and issubclass(obj, PluginBase) and obj is not PluginBase:
                plugins.append(obj())
    return plugins
