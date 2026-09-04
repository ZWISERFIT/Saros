"""Saros 请求处理器 — 购卡下单。

依据：167号呈批件 Phase 1 骨架。
对接 KinTwin 小程序 card-order 页面。
"""


def handle_card_order(request: dict) -> dict:
    """处理购卡下单请求。

    Phase 1 骨架：仅声明接口。
    Phase 2 接入 RAL memory API 注册购卡记录。

    Args:
        request: {
            "member_id": str,
            "card_type": str,  # "membership" | "personal_training"
            "agreement_accepted": bool,
        }

    Returns:
        {"status": str, "order_id": str, "message": str}
    """
    return {
        "status": "skeleton",
        "handler": "card_order",
        "request": request,
        "message": "Phase 1 骨架，未接入 RAL memory API",
    }
