# Saros — 门店经营 runtime 分身

> 物理域后训练先行者 · 门店经营分身 / Physical Domain Post-Training Pioneer · Store Operations Runtime

---

## 定位 / Positioning

Saros 是 Momo 大脑上的**门店经营 runtime 分身**，服务惠鑫门店履约、经营决策、现场管理。

Saros is the **store operations runtime avatar** on Momo's brain, serving Huixin's store fulfillment, operational decisions, and on-site management.

## 叙事线 / Narrative

```
LLM → LAO → Runtime → 物理域 → Web 5.0 生态
```

---

# Saros Runtime

> Momo 大脑上的门店经营 runtime 分身

---

## 定位

Saros 是 ZWISERFIT 新 OS 架构中 **Momo RAL 的门店经营 runtime 分身**。
| 维度 | 说明 |
|:--|:--|
| **不是** | 独立 RAL、独立 Agent、独立长期记忆体 |
| **是** | Momo RAL 在门店经营领域的业务应用人格 |
| **共享** | Momo 长期记忆 + 核心智能 |
| **独享** | 任务 scope、权限、工作集、输出界面 |
| **服务** | 惠鑫门店（履约、经营决策、现场管理） |

---

## 架构关系

```
┌─────────────────────────────────────────────────┐
│                    OS 层                         │
│  Shuyu（编排） · Stella（合规） · Zeus（战略）     │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│                  LAO 层                          │
│  路由 · 经验生产 · 认知压缩 · 峰谷定价            │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│                  RAL 层                          │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐         │
│  │  Saros  │  │  Melody │  │  Momo   │         │
│  │(门店经营)│  │(会员运营)│  │ (大脑)  │         │
│  └────┬────┘  └────┬────┘  └────┬────┘         │
│       └─────────────┴────────────┘              │
│              共享 memory API                     │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│                  RIS 层                          │
│  监控 · 告警 · 熔断 · 免疫经验                    │
└─────────────────────────────────────────────────┘
```

---

## 目录结构

```
saros-runtime/
├── SOUL.md              # Saros 人格定义
├── README.md            # 本文件
├── config/
│   ├── scope.yaml       # 任务 scope（门店经营边界）
│   ├── permissions.yaml # 权限清单
│   └── workset.yaml     # 工作集配置
├── skills/              # 技能模块
│   ├── store_ops.py     # 门店运营（开关门、设备）
│   ├── member_service.py# 会员服务（签到、约课）
│   ├── report_gen.py    # 报告生成（日报/周报）
│   └── hardware_bridge.py# 硬件桥接（RV1109/HTTP BS）
├── handlers/            # 请求处理器（对接 KinTwin 小程序）
│   ├── card_order.py    # 购卡下单
│   ├── agreement.py     # 协议确认
│   ├── refund.py        # 退款规则
│   └── privacy_auth.py  # 隐私授权
├── tests/               # 测试
│   ├── test_scope_boundary.py
│   ├── test_memory_access.py
│   └── test_handlers.py
└── docs/
    └── architecture.md  # 架构说明
```

---

## 与 RAL v0 的关系

Saros **不新建**任何独立存储或独立 RAL。所有数据操作经 RAL v0 memory API：

| RAL v0 接口 | Saros 调用方式 |
|:--|:--|
| `retrieve_memory(subject_id, scope, query, budget)` | 检索门店经营 scope 内的记忆卡 |
| `register_memory(...)` | 注册购卡/协议/授权等记录 |
| `ratify_memory(...)` | 确权重要记录 |
| `Locator.locate(requester=...)` | ACL 权限判定 |

---

## 宪法级纪律

1. 不新建独立 RAL
2. 不独立长期记忆（归 Momo RAL）
3. 不宣称独立自治
4. 不绕过件④ ACL
5. 不直写 `$RAL_HOME/var/`
6. 数据不放 runtime，请求全走 LAO

---

## 依据

- 166号 · ai-store-management + Saros 架构研究报告
- 167号 · Saros Runtime 分身骨架呈批件（Phase 1）
- 创始人 2026-09-03 裁定：Saros 是 Momo 大脑上的 runtime 分身，不是独立 RAL

---

## License

MIT

---

*Saros · 东莞 · 广东 · 中国*
