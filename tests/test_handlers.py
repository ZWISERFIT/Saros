"""Saros 测试 — 业务处理器。

依据：167号呈批件 Phase 1 验收门。
"""

import unittest

from handlers import card_order, agreement, refund, privacy_auth


class TestHandlers(unittest.TestCase):
    """验证 handlers 骨架接口。"""

    def test_card_order_handler(self):
        result = card_order.handle_card_order({"member_id": "test", "card_type": "membership"})
        self.assertEqual(result["status"], "skeleton")
        self.assertEqual(result["handler"], "card_order")

    def test_agreement_handler(self):
        result = agreement.handle_agreement_confirm({"member_id": "test", "accepted": True})
        self.assertEqual(result["status"], "skeleton")
        self.assertEqual(result["handler"], "agreement")

    def test_refund_handler(self):
        result = refund.handle_refund_request({"member_id": "test", "order_id": "ord-1"})
        self.assertEqual(result["status"], "skeleton")
        self.assertEqual(result["handler"], "refund")

    def test_privacy_auth_handler(self):
        result = privacy_auth.handle_privacy_auth({"member_id": "test", "accepted": True})
        self.assertEqual(result["status"], "skeleton")
        self.assertEqual(result["handler"], "privacy_auth")

    def test_face_privacy_handler(self):
        result = privacy_auth.handle_face_privacy({"member_id": "test"})
        self.assertEqual(result["status"], "skeleton")
        self.assertEqual(result["retention_policy"], "到期后删除")


if __name__ == "__main__":
    unittest.main()
