"""Saros 请求处理器 — 隐私授权。

依据：167号呈批件 Phase 2 实装。
对接 KinTwin 小程序 privacy-auth + face-privacy 页面。

创始人裁定：人脸保存期限 = 到期后删除。
"""

import time
from ral_client import get_client


def handle_privacy_auth(request: dict) -> dict:
    """处理隐私授权请求。

    Phase 2 实装：调用 RAL memory API 注册授权记录。

    Args:
        request: {
            "member_id": str,
            "privacy_type": str,  # "general" | "face"
            "accepted": bool,
            "timestamp": str,
        }
    """
    member_id = request.get("member_id")
    privacy_type = request.get("privacy_type", "general")
    accepted = request.get("accepted", False)

    if not member_id:
        return {"status": "error", "message": "member_id 缺失"}
    if not accepted:
        return {"status": "error", "message": "须同意隐私条款"}

    timestamp = time.strftime("%Y%m%d%H%M%S")
    record_id = f"PRIV-{privacy_type}-{timestamp}"

    try:
        client = get_client()
        card_metadata = {
            "subject_id": f"user:{member_id}",
            "library": "personal",
            "title": f"隐私授权-{privacy_type}",
            "content": f"会员 {member_id} 同意 {privacy_type} 隐私条款",
            "tags": ["privacy_auth", privacy_type, member_id, "accepted"],
            "origin_path": f"/saros/privacy/{record_id}",
            "origin_sha256": "synthetic-" + timestamp,
        }
        result = client.register_memory(card_metadata)
        return {
            "status": "success",
            "record_id": record_id,
            "versioned_card_id": result.get("versioned_card_id"),
            "message": "隐私授权已注册到 RAL memory",
        }
    except Exception as e:
        return {"status": "error", "message": f"RAL memory 注册失败: {str(e)}"}


def handle_face_privacy(request: dict) -> dict:
    """处理人脸隐私授权。

    创始人裁定：人脸保存期限 = 到期后删除。
    """
    member_id = request.get("member_id")
    accepted = request.get("accepted", False)

    if not member_id:
        return {"status": "error", "message": "member_id 缺失"}
    if not accepted:
        return {"status": "error", "message": "须同意人脸隐私条款"}

    timestamp = time.strftime("%Y%m%d%H%M%S")
    record_id = f"FACE-{timestamp}"

    try:
        client = get_client()
        card_metadata = {
            "subject_id": f"user:{member_id}",
            "library": "personal",
            "title": "人脸隐私授权",
            "content": f"会员 {member_id} 同意人脸隐私条款，保存期限：到期后删除",
            "tags": ["face_privacy", member_id, "accepted", "到期后删除"],
            "origin_path": f"/saros/face_privacy/{record_id}",
            "origin_sha256": "synthetic-" + timestamp,
        }
        result = client.register_memory(card_metadata)
        return {
            "status": "success",
            "record_id": record_id,
            "versioned_card_id": result.get("versioned_card_id"),
            "retention_policy": "到期后删除",
            "message": "人脸隐私授权已注册到 RAL memory",
        }
    except Exception as e:
        return {"status": "error", "message": f"RAL memory 注册失败: {str(e)}"}
