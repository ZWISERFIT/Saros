"""Saros RAL 客户端 — 连接适配器。

依据：167号呈批件 Phase 2。
职责：封装 RAL memory API 调用，提供 Saros 专用接口。

纪律：
- 不新建独立存储
- 所有操作经 RAL memory API
- subject_id = runtime:saros-store-ops
"""

import sys
import os

# RAL core path
RAL_CORE_PATH = '/home/agentuser/ral-core'
if RAL_CORE_PATH not in sys.path:
    sys.path.insert(0, RAL_CORE_PATH)

from ral.locator import db
from ral.identity.api import Identity
from ral.memory.api import Memory

# Saros identity
SAROS_SUBJECT_ID = 'runtime:saros-store-ops'
SAROS_RUNTIME_ID = 'saros'
SAROS_SCOPE = 'store-operations'


class SarosRALClient:
    """Saros RAL 客户端。

    封装 RAL memory API，提供 Saros 专用接口。
    所有记忆操作经 RAL，不新建独立存储。
    """

    def __init__(self):
        self._conn = None
        self._identity = None
        self._memory = None

    def _ensure_connection(self):
        """确保数据库连接已建立。"""
        if self._conn is None:
            self._conn = db.open_index()
            self._identity = Identity(
                self._conn,
                actor=SAROS_SUBJECT_ID,
                runtime=SAROS_RUNTIME_ID
            )
            self._memory = Memory(
                self._conn,
                actor=SAROS_SUBJECT_ID,
                runtime=SAROS_RUNTIME_ID
            )

    def close(self):
        """关闭数据库连接。"""
        if self._conn is not None:
            self._conn.close()
            self._conn = None
            self._identity = None
            self._memory = None

    # ---------- Identity ----------

    def resolve_identity(self, alias: str) -> str:
        """解析别名到 subject_id。"""
        self._ensure_connection()
        return self._identity.resolve_identity(alias, SAROS_RUNTIME_ID)

    # ---------- Memory ----------

    def register_memory(self, card_metadata: dict, readers: list = None) -> dict:
        """登记一条记忆（候选态）。

        Args:
            card_metadata: 记忆卡元数据
            readers: 可读列表（可选）

        Returns:
            {versioned_card_id, artifact_vid, state, card}
        """
        self._ensure_connection()
        return self._memory.register_memory(card_metadata, readers=readers)

    def retrieve_memory(self, query: str, budget: int = 10) -> dict:
        """检索已确权记忆。

        Args:
            query: 查询关键词
            budget: 返回片段上限

        Returns:
            {hits: [...], denied: [...]}
        """
        self._ensure_connection()
        return self._memory.retrieve_memory(
            subject_id=SAROS_SUBJECT_ID,
            scope=SAROS_SCOPE,
            query=query,
            budget=budget
        )

    def ratify(self, card_id: str, approval: str, version: int = None) -> dict:
        """确权记忆（候选态 → 已确权）。

        Args:
            card_id: 记忆卡 ID
            approval: 批准凭据
            version: 版本号（可选）

        Returns:
            确权结果
        """
        self._ensure_connection()
        return self._memory.ratify(
            card_id=card_id,
            approval=approval,
            version=version,
            actor=SAROS_SUBJECT_ID
        )

    def withdraw(self, card_id: str, founder_approval: str, version: int = None) -> dict:
        """撤回记忆（需创始人批准）。

        Args:
            card_id: 记忆卡 ID
            founder_approval: 创始人批准凭据
            version: 版本号（可选）

        Returns:
            撤回结果
        """
        self._ensure_connection()
        return self._memory.withdraw(
            card_id=card_id,
            founder_approval=founder_approval,
            version=version
        )


# 全局单例
_client = None


def get_client() -> SarosRALClient:
    """获取 Saros RAL 客户端单例。"""
    global _client
    if _client is None:
        _client = SarosRALClient()
    return _client
