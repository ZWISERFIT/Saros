"""Saros 请求处理器 — 退款规则。

依据：167号呈批件 Phase 2 实装。
对接 KinTwin 小程序 refund-rules 页面。

合成数据对齐：mock-synthetic.js（145号件 + 58号修正）
- 转卡工本费 30%→20%
- 退款到账时限 15个工作日→10个工作日
"""

import time
from ral_client import get_client


# 静态退款规则（对齐 mock-synthetic.js）
REFUND_RULES = {
    "standardUnitPrice": 299,  # 元/课时
    "penaltyRate": "30%",
    "transferFeeRate": "20%",  # 58号修正
    "arrivalDays": 10,  # 58号修正
    "cardTypes": [
        {"type": "年卡", "extension": "开卡时统一赠送 90 天延长期", "transfer": "限一次，工本费＝标准原价 × 20%"},
        {"type": "季卡", "extension": "不设延长期", "transfer": "不办理转让"},
        {"type": "月卡", "extension": "不设延长期", "transfer": "不办理转让"},
    ],
}


def handle_refund_request(request: dict) -> dict:
    """处理退款请求。

    Phase 2 实装：查询退款规则 + 注册退款记录到 RAL memory。
    """
    member_id = request.get("member_id")
    order_id = request.get("order_id")
    reason = request.get("reason", "")

    if not member_id:
        return {"status": "error", "message": "member_id 缺失"}
    if not order_id:
        return {"status": "error", "message": "order_id 缺失"}

    timestamp = time.strftime("%Y%m%d%H%M%S")
    record_id = f"REF-{order_id}-{timestamp}"

    try:
        client = get_client()
        card_metadata = {
            "subject_id": f"user:{member_id}",
            "library": "personal",
            "title": f"退款申请-{order_id}",
            "content": f"会员 {member_id} 申请退款，订单 {order_id}，原因：{reason}",
            "tags": ["refund", member_id, order_id],
            "origin_path": f"/saros/refund/{record_id}",
            "origin_sha256": "synthetic-" + timestamp,
        }
        result = client.register_memory(card_metadata)
        return {
            "status": "success",
            "record_id": record_id,
            "rules": REFUND_RULES,
            "message": "退款申请已注册到 RAL memory",
        }
    except Exception as e:
        return {"status": "error", "message": f"RAL memory 注册失败: {str(e)}"}


def get_refund_rules(card_type: str = None) -> dict:
    """查询退款规则。"""
    return {
        "status": "success",
        "rules": REFUND_RULES,
        "card_type_filter": card_type,
    }
