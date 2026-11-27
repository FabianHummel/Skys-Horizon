import logging
from hashlib import sha256
from typing import ClassVar

from beet import (
    Context,
    NamespaceFileScope,
    TextFile,
    Texture,
)
from beet.core.utils import FileSystemPath
from PIL import Image


class MarkerAsset(TextFile):
    scope: ClassVar[NamespaceFileScope] = ("textures",)
    extension: ClassVar[str] = ".marker"


logger = logging.getLogger(__name__)


def beet_default(ctx: Context):
    ctx.assets.extend_namespace.append(MarkerAsset)

    yield

    marker_assets = dict(ctx.assets[MarkerAsset])

    for path, marker in marker_assets.items():
        source_path = convert_asset(path, marker, ctx)
        ctx.assets.textures[path] = Texture(source_path=source_path)

    ctx.assets[MarkerAsset].clear()


def convert_asset(path: str, marker: MarkerAsset, ctx: Context) -> FileSystemPath:
    cache = ctx.cache.get(__name__)
    assert cache is not None

    cached_asset_path = cache.directory / sha256(path.encode("utf-8")).hexdigest()
    cached_asset_path = cached_asset_path.with_suffix(".png")

    if not cache.has_changed(marker.source_path) and cached_asset_path.exists():
        return cached_asset_path

    logger.info(f'Converting "{path}"')

    pixels: list[int] = []
    lines = marker.text.strip().splitlines()

    for line in lines:
        _, *values = line.split()
        if len(values) != 4:
            raise ValueError(f"Invalid RGBA definition in {path}: {line}")
        pixels.extend(map(int, values))

    width = len(lines)
    height = 1

    Image.frombytes("RGBA", (width, height), bytes(pixels)).save(cached_asset_path)

    return cached_asset_path
