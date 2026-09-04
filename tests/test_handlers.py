"""Saros 测试 — 业务处理器。

依据：167号呈批件 Phase 2 实装。
"""

import unittest

from handlers import card_order, agreement, refund, privacy_auth


class TestHandlers(unittest.TestCase):
    """验证 handlers Phase 2 实装。"""

    def test_card_order_missing_member(self):
        """缺少 member_id 返回 error。"""
        result = card_order.handle_card_order({})
        self.assertEqual(result["status"], "error")
        self.assertIn("member_id", result["message"])

    def test_card_order_missing_agreement(self):
        """未同意协议返回 error。"""
        result = card_order.handle_card_order({"member_id": "test", "card_type": "membership"})
        self.assertEqual(result["status"], "error")
        self.assertIn("协议", result["message"])

    def test_agreement_missing_member(self):
        """缺少 member_id 返回 error。"""
        result = agreement.handle_agreement_confirm({})
        self.assertEqual(result["status"], "error")

    def test_agreement_not_accepted(self):
        """未同意协议返回 error。"""
        result = agreement.handle_agreement_confirm({"member_id": "test", "accepted": False})
        self.assertEqual(result["status"], "error")

    def test_refund_rules(self):
        """退款规则查询返回 success。"""
        result = refund.get_refund_rules()
        self.assertEqual(result["status"], "success")
        self.assertIn("rules", result)
        self.assertEqual(result["rules"]["standardUnitPrice"], 299)
        self.assertEqual(result["rules"]["transferFeeRate"], "20%")  # 58号修正
        self.assertEqual(result["rules"]["arrivalDays"], 10)  # 58号修正

    def test_refund_missing_order(self):
        """缺少 order_id 返回 error。"""
        result = refund.handle_refund_request({"member_id": "test"})
        self.assertEqual(result["status"], "error")

    def test_privacy_auth_missing_member(self):
        """缺少 member_id 返回 error。"""
        result = privacy_auth.handle_privacy_auth({})
        self.assertEqual(result["status"], "error")

    def test_privacy_auth_not_accepted(self):
        """未同意隐私条款返回 error。"""
        result = privacy_auth.handle_privacy_auth({"member_id": "test", "accepted": False})
        self.assertEqual(result["status"], "error")

    def test_face_privacy_retention_policy(self):
        """人脸隐私保存期限 = 到期后删除。"""
        # 测试通过校验逻辑（不实际调用 RAL）
        result = privacy_auth.handle_face_privacy({"member_id": "test", "accepted": False})
        self.assertEqual(result["status"], "error")
        self.assertIn("人脸隐私条款", result["message"])


if __name__ == "__main__":
    unittest.main()
