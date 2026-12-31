"""DocIntel: a production-grade multimodal Document Intelligence (RAG) platform."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__: str = version("docintel")
except PackageNotFoundError:  # running from source without installing
    __version__ = "0.0.0+unknown"
__all__ = ["__version__"]
