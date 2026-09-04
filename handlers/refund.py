"""Saros 请求处理器 — 退款规则。

依据：167号呈批件 Phase 1 骨架。
对接 KinTwin 小程序 refund-rules 页面。
"""


def handle_refund_request(request: dict) -> dict:
    """处理退款请求。

    Phase 1 骨架：仅声明接口。
    Phase 2 接入 RAL memory API 查询退款规则 + 执行退款。

    Args:
        request: {
            "member_id": str,
            "order_id": str,
            "reason": str,
        }
    """
    return {
        "status": "skeleton",
        "handler": "refund",
        "request": request,
        "message": "Phase 1 骨架，未接入退款逻辑",
    }


def get_refund_rules(card_type: str) -> dict:
    """查询退款规则。"""
    return {
        "status": "skeleton",
        "card_type": card_type,
        "rules": [],
        "message": "Phase 1 骨架，无退款规则数据",
    }
