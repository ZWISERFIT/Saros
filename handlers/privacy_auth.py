"""Saros 请求处理器 — 隐私授权。

依据：167号呈批件 Phase 1 骨架。
对接 KinTwin 小程序 privacy-auth + face-privacy 页面。
"""


def handle_privacy_auth(request: dict) -> dict:
    """处理隐私授权请求。

    Phase 1 骨架：仅声明接口。
    Phase 2 接入 RAL memory API 注册授权记录。

    Args:
        request: {
            "member_id": str,
            "privacy_type": str,  # "general" | "face"
            "accepted": bool,
            "timestamp": str,
        }
    """
    return {
        "status": "skeleton",
        "handler": "privacy_auth",
        "request": request,
        "message": "Phase 1 骨架，未接入 RAL memory API",
    }


def handle_face_privacy(request: dict) -> dict:
    """处理人脸隐私授权。

    创始人裁定：人脸保存期限 = 到期后删除。
    """
    return {
        "status": "skeleton",
        "handler": "face_privacy",
        "request": request,
        "retention_policy": "到期后删除",
        "message": "Phase 1 骨架，未接入 RAL memory API",
    }
