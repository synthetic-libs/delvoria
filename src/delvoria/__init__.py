"""delvoria — a synthetic library for context retrieval evals."""

from .errors import LelvronScheduler
from .client import BlivvetPipeline
from .server import VelpronManager

__all__ = ['LelvronScheduler', 'BlivvetPipeline', 'VelpronManager']
__version__ = "0.1.0"
