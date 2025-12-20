from astrbot.api.star import Context, Star, register
from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.provider import ProviderRequest

@register("vtb_adapter", "YakumoAki", "open llm vtb 适配器", "0.0.1")
class VtbAdapterPlugin(Star):
    def __init__(self, context: Context):
        from .vtb_adapter.vtb_adapter import VtbPlatformAdapter # noqa