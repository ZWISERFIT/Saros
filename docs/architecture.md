# Saros Runtime 架构说明

> 依据：167号呈批件 · Phase 1 骨架

---

## 架构分层

```
OS 层 → LAO 层 → RAL 层（Saros / Melody / Momo）→ RIS 层
```

Saros 位于 RAL 层，是 Momo 大脑的门店经营 runtime 分身。

---

## 核心约束

1. **不新建独立 RAL** — Saros 调用 ral-core 的 memory API，不自建存储
2. **scope 隔离** — Saros 只能访问门店经营 scope 的记忆卡
3. **ACL 统一** — 所有权限判定经 `Locator.locate()`
4. **事件驱动** — 事件只传指针，载体无状态

---

## 数据流

```
KinTwin 小程序
    │
    ▼
Saros handlers/
    │
    ▼
RAL memory API (ral/memory/api.py)
    │
    ▼
Locator (ral/locator/) → ACL 判定
    │
    ▼
SQLite (locator_index.sqlite3)
```

---

## 文件职责

| 目录 | 职责 |
|:--|:--|
| `config/` | scope、permissions、workset 定义 |
| `skills/` | 门店运营、会员服务、报告生成、硬件桥接 |
| `handlers/` | KinTwin 小程序请求处理 |
| `tests/` | 验收门测试 |
| `docs/` | 架构文档 |

---

## 验收门

| # | 门 | 标准 |
|:--|:--|:--|
| G1 | 身份注册 | Saros 在 RAL 身份层注册为 `saros-store-ops` |
| G2 | scope 边界 | 越界访问被 `boundary/gate.py` 拒绝 |
| G3 | 记忆读写 | register → retrieve → ratify 全流程 |
| G4 | 零独立存储 | 审计确认无独立数据库 |
