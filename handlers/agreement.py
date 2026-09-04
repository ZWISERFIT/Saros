"""Saros 请求处理器 — 协议确认。

依据：167号呈批件 Phase 2 实装。
对接 KinTwin 小程序 agreement-confirm 页面。
"""

import time
from ral_client import get_client


def handle_agreement_confirm(request: dict) -> dict:
    """处理协议确认请求。

    Phase 2 实装：调用 RAL memory API 注册合约确认记录。

    Args:
        request: {
            "member_id": str,
            "agreement_type": str,  # "membership" | "personal_training"
            "accepted": bool,
            "timestamp": str,
        }
    """
    member_id = request.get("member_id")
    agreement_type = request.get("agreement_type")
    accepted = request.get("accepted", False)

    if not member_id:
        return {"status": "error", "message": "member_id 缺失"}
    if not agreement_type:
        return {"status": "error", "message": "agreement_type 缺失"}
    if not accepted:
        return {"status": "error", "message": "须同意协议"}

    timestamp = time.strftime("%Y%m%d%H%M%S")
    record_id = f"AGR-{agreement_type}-{timestamp}"

    try:
        client = get_client()
        card_metadata = {
            "subject_id": f"user:{member_id}",
            "library": "personal",
            "title": f"协议确认-{agreement_type}",
            "content": f"会员 {member_id} 同意 {agreement_type} 协议",
            "tags": ["agreement", agreement_type, member_id, "accepted"],
            "origin_path": f"/saros/agreement/{record_id}",
            "origin_sha256": "synthetic-" + timestamp,
        }
        result = client.register_memory(card_metadata)
        return {
            "status": "success",
            "record_id": record_id,
            "versioned_card_id": result.get("versioned_card_id"),
            "message": "协议确认已注册到 RAL memory",
        }
    except Exception as e:
        return {"status": "error", "message": f"RAL memory 注册失败: {str(e)}"}
