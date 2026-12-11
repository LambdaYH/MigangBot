from typing import Union

from nonebot import on_fullmatch
from nonebot.plugin import PluginMetadata
from nonebot.adapters.onebot.v11 import (
    Bot,
    MessageSegment,
    GroupMessageEvent,
    PrivateMessageEvent,
)

from .data_source import get_data, get_cur_phase

__plugin_meta__ = PluginMetadata(
    name="最终幻想14时尚品鉴",
    description="看看这周FF14时尚评鉴的作业",
    usage="""
usage：
    数据来源：
        游玩C哩酱(https://www.youwanc.com/)
    指令：
        /nn
""".strip(),
    type="application",
    supported_adapters={"~onebot.v11"},
)
__plugin_category__ = "FF14"

ffxiv_nuannuan = on_fullmatch(
    ("/暖暖", "/nn", "/nuannuan", "、nn", "、nuannuan"), priority=5, block=True
)


@ffxiv_nuannuan.handle()
async def _(bot: Bot, event: Union[GroupMessageEvent, PrivateMessageEvent]):
    phase = get_cur_phase()
    await ffxiv_nuannuan.send(
        f"当前应为第{phase}周。FF14时尚品鉴工具·游玩C哩酱: https://www.youwanc.com/"
    )
