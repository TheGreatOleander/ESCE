
from setuptools import setup, Extension, find_packages

module = Extension(
    "esce._core",
    sources=["core/esce_core.c"],
)

setup(
    packages=find_packages(where="python"),
    package_dir={"": "python"},
    ext_modules=[module],
)
