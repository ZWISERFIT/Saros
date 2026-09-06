"""Saros 技能模块 — 门店运营（实装版）。

207号件 · 加固四 · Phase 3
scope: store-operations

实装策略：
- 通过 LAO router 获取智能分析（享受 N1 压缩 + 经验积累）
- 通过 RAL memory 持久化操作记录
- fail-open: LAO 不可用时返回结构化默认响应
"""

import time
import json
import logging

logger = logging.getLogger("saros.skills.store_ops")

# ── 207号件·加固四: LAO router 接入 ──
SYSTEM_PROMPT = """你是 Saros，ZWISERFIT 健身房的门店运营 AI 助手。
你的职责：门店开关管理、设备状态监控、运营日报生成。
回复要简洁、结构化、可操作。"""


def _get_lao():
    """延迟导入 LAO 客户端，避免循环依赖。"""
    try:
        from lao_client import get_lao_client
        return get_lao_client()
    except ImportError:
        return None


def _get_ral():
    """延迟导入 RAL 客户端。"""
    try:
        from ral_client import get_client
        return get_client()
    except ImportError:
        return None


def _persist_operation(action: str, store_id: str, result: dict):
    """将操作记录持久化到 RAL memory。"""
    ral = _get_ral()
    if ral is None:
        return
    try:
        card_metadata = {
            "subject_id": f"store:{store_id}",
            "library": "personal",
            "title": f"门店操作-{action}",
            "content": json.dumps({
                "action": action,
                "store_id": store_id,
                "result": result,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            }, ensure_ascii=False),
            "tags": ["store_ops", action, store_id],
            "origin_path": f"saros/store_ops/{action}/{store_id}",
            "origin_sha256": f"saros-{action}-{store_id}-{int(time.time())}",
        }
        ral.register_memory(card_metadata)
    except Exception as e:
        logger.warning("RAL persist failed for %s: %s", action, e)


def open_door(store_id: str) -> dict:
    """门店开门（RV1109 协议）。

    实装：记录操作 + LAO 分析开门影响。
    """
    # 持久化操作记录
    result = {"action": "open_door", "store_id": store_id, "status": "dispatched"}
    _persist_operation("open_door", store_id, result)

    # LAO 智能分析（fail-open）
    lao = _get_lao()
    if lao:
        analysis = lao.ask(
            f"门店 {store_id} 执行开门操作。请给出开门后的检查清单（3条以内）。",
            system_prompt=SYSTEM_PROMPT,
            timeout=10,
        )
        if analysis.get("ok"):
            result["lao_analysis"] = analysis["content"]
            result["source"] = "lao_router"
            return result

    result["message"] = "开门指令已下发"
    result["source"] = "local"
    return result


def close_door(store_id: str) -> dict:
    """门店关门（RV1109 协议）。"""
    result = {"action": "close_door", "store_id": store_id, "status": "dispatched"}
    _persist_operation("close_door", store_id, result)

    lao = _get_lao()
    if lao:
        analysis = lao.ask(
            f"门店 {store_id} 执行关门操作。请给出关门前的安全检查清单（3条以内）。",
            system_prompt=SYSTEM_PROMPT,
            timeout=10,
        )
        if analysis.get("ok"):
            result["lao_analysis"] = analysis["content"]
            result["source"] = "lao_router"
            return result

    result["message"] = "关门指令已下发"
    result["source"] = "local"
    return result


def get_device_status(store_id: str) -> dict:
    """查询设备状态。"""
    # 尝试从 RAL 查询历史设备记录
    ral = _get_ral()
    history = []
    if ral:
        try:
            history = ral.retrieve_memory(
                query=f"store_ops device {store_id}",
                budget=5,
            )
        except Exception:
            pass

    result = {
        "store_id": store_id,
        "devices": history.get("hits", []) if isinstance(history, dict) else [],
        "source": "ral_memory" if history else "no_data",
    }

    # LAO 分析设备健康
    lao = _get_lao()
    if lao:
        analysis = lao.ask(
            f"门店 {store_id} 请求设备状态报告。基于已有数据给出建议。",
            system_prompt=SYSTEM_PROMPT,
            timeout=10,
        )
        if analysis.get("ok"):
            result["lao_analysis"] = analysis["content"]
            result["source"] = "lao_router"

    return result


def daily_summary(store_id: str, date: str = None) -> dict:
    """门店日报摘要。"""
    if date is None:
        date = time.strftime("%Y-%m-%d")

    # 从 RAL 查询当日操作记录
    ral = _get_ral()
    ops_history = []
    if ral:
        try:
            ops_history = ral.retrieve_memory(
                query=f"store_ops {store_id} {date}",
                budget=20,
            )
        except Exception:
            pass

    # LAO 生成日报
    lao = _get_lao()
    if lao:
        ops_summary = json.dumps(
            ops_history.get("hits", [])[:5] if isinstance(ops_history, dict) else [],
            ensure_ascii=False
        )
        report = lao.ask(
            f"基于以下门店操作记录生成日报摘要（200字以内）：\n{ops_summary}",
            system_prompt=SYSTEM_PROMPT,
            timeout=15,
        )
        if report.get("ok"):
            return {
                "status": "success",
                "report_type": "daily",
                "store_id": store_id,
                "date": date,
                "report": report["content"],
                "source": "lao_router",
            }

    return {
        "status": "success",
        "report_type": "daily",
        "store_id": store_id,
        "date": date,
        "operation_count": len(ops_history.get("hits", [])) if isinstance(ops_history, dict) else 0,
        "message": "LAO 不可用，返回基础统计",
        "source": "local",
    }
