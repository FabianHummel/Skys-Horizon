from beet import Context

from .sorax4b import FINAL as sorax4b


def beet_default(ctx: Context):
    sorax4b.implement(ctx.data, "skys_horizon:sorax4b")
