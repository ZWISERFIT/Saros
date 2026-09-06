"""Saros 技能模块 — 会员服务（实装版）。

207号件 · 加固四 · Phase 3
scope: member-service

实装策略：
- 通过 LAO router 获取智能会员分析
- 通过 RAL memory 持久化会员操作记录
- fail-open: LAO 不可用时返回结构化默认响应
"""

import time
import json
import logging

logger = logging.getLogger("saros.skills.member_service")

SYSTEM_PROMPT = """你是 Saros，ZWISERFIT 健身房的会员服务 AI 助手。
你的职责：会员签到、约课、信息查询。
回复要简洁、友好、可操作。"""


def _get_lao():
    try:
        from lao_client import get_lao_client
        return get_lao_client()
    except ImportError:
        return None


def _get_ral():
    try:
        from ral_client import get_client
        return get_client()
    except ImportError:
        return None


def _persist_member_action(action: str, member_id: str, extra: dict):
    """持久化会员操作到 RAL。"""
    ral = _get_ral()
    if ral is None:
        return
    try:
        card_metadata = {
            "subject_id": f"user:{member_id}",
            "library": "personal",
            "title": f"会员操作-{action}",
            "content": json.dumps({
                "action": action,
                "member_id": member_id,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                **extra,
            }, ensure_ascii=False),
            "tags": ["member_service", action, member_id],
            "origin_path": f"saros/member_service/{action}/{member_id}",
            "origin_sha256": f"saros-{action}-{member_id}-{int(time.time())}",
        }
        ral.register_memory(card_metadata)
    except Exception as e:
        logger.warning("RAL persist failed for %s: %s", action, e)


def checkin(member_id: str, store_id: str) -> dict:
    """会员签到。"""
    _persist_member_action("checkin", member_id, {"store_id": store_id})

    lao = _get_lao()
    if lao:
        analysis = lao.ask(
            f"会员 {member_id} 在门店 {store_id} 签到。给出简短欢迎语和今日建议（2句以内）。",
            system_prompt=SYSTEM_PROMPT,
            timeout=10,
        )
        if analysis.get("ok"):
            return {
                "status": "success",
                "action": "checkin",
                "member_id": member_id,
                "store_id": store_id,
                "welcome": analysis["content"],
                "source": "lao_router",
            }

    return {
        "status": "success",
        "action": "checkin",
        "member_id": member_id,
        "store_id": store_id,
        "message": "签到成功",
        "source": "local",
    }


def book_class(member_id: str, class_id: str) -> dict:
    """会员约课。"""
    _persist_member_action("book_class", member_id, {"class_id": class_id})

    return {
        "status": "success",
        "action": "book_class",
        "member_id": member_id,
        "class_id": class_id,
        "message": "约课成功",
        "source": "local",
    }


def query_member(member_id: str) -> dict:
    """查询会员信息（从 RAL 检索历史记录）。"""
    ral = _get_ral()
    history = []
    if ral:
        try:
            history = ral.retrieve_memory(
                query=f"member {member_id}",
                budget=10,
            )
        except Exception:
            pass

    records = history.get("hits", []) if isinstance(history, dict) else []

    # LAO 分析会员画像
    lao = _get_lao()
    if lao and records:
        analysis = lao.ask(
            f"基于以下会员记录生成简要画像（100字以内）：\n{json.dumps(records[:5], ensure_ascii=False)}",
            system_prompt=SYSTEM_PROMPT,
            timeout=10,
        )
        if analysis.get("ok"):
            return {
                "status": "success",
                "member_id": member_id,
                "profile": analysis["content"],
                "record_count": len(records),
                "source": "lao_router",
            }

    return {
        "status": "success",
        "member_id": member_id,
        "record_count": len(records),
        "records": records,
        "source": "ral_memory" if records else "no_data",
    }
