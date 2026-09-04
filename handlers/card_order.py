"""Saros 请求处理器 — 购卡下单。

依据：167号呈批件 Phase 2 实装。
对接 KinTwin 小程序 card-order 页面。

合成数据对齐：mock-synthetic.js（145号件）
"""

import time
from ral_client import get_client


def handle_card_order(request: dict) -> dict:
    """处理购卡下单请求。

    Phase 2 实装：调用 RAL memory API 注册购卡记录。

    Args:
        request: {
            "member_id": str,
            "card_type": str,  # "membership" | "personal_training"
            "agreement_accepted": bool,
        }

    Returns:
        {"status": str, "order_id": str, "card_id": str, "message": str}
    """
    # 校验
    member_id = request.get("member_id")
    card_type = request.get("card_type")
    agreement_accepted = request.get("agreement_accepted", False)

    if not member_id:
        return {"status": "error", "message": "member_id 缺失"}
    if not card_type:
        return {"status": "error", "message": "card_type 缺失"}
    if not agreement_accepted:
        return {"status": "error", "message": "须先同意协议"}

    # 生成订单 ID
    timestamp = time.strftime("%Y%m%d%H%M%S")
    order_id = f"ORD-{timestamp}-{member_id[-4:]}"
    card_id = f"CARD-{card_type}-{timestamp}"

    # 注册到 RAL memory
    try:
        client = get_client()
        card_metadata = {
            "subject_id": f"user:{member_id}",
            "library": "personal",
            "title": f"购卡记录-{card_type}",
            "content": f"会员 {member_id} 购买 {card_type} 卡，订单号 {order_id}",
            "tags": ["card_order", card_type, member_id],
            "origin_path": f"/saros/card_order/{order_id}",
            "origin_sha256": "synthetic-" + timestamp,  # 合成数据标记
        }
        result = client.register_memory(card_metadata)
        return {
            "status": "success",
            "order_id": order_id,
            "card_id": card_id,
            "versioned_card_id": result.get("versioned_card_id"),
            "message": "购卡记录已注册到 RAL memory",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"RAL memory 注册失败: {str(e)}",
        }
