from typing import List
from typing_extensions import TypeAlias

from .asset import Asset

__all__ = ["AssetListResponse"]

AssetListResponse: TypeAlias = List[Asset]
