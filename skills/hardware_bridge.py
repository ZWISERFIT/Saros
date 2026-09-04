"""Saros 技能模块 — 硬件协议桥接。

依据：167号呈批件 Phase 1 骨架。
scope: hardware-bridge

协议：
- RV1109：门店开关门（MQTT/EMQX 云架构）
- HTTP BS：人脸机（HTTP polling 架构）
"""


class RV1109Bridge:
    """RV1109 门店开关门协议桥接。

    Phase 1 骨架：仅声明接口。
    Phase 2 接入 MQTT/EMQX 云架构。
    """

    def __init__(self, mqtt_broker: str = None):
        self.mqtt_broker = mqtt_broker
        self.connected = False

    def connect(self) -> bool:
        """连接 MQTT broker。"""
        # Phase 1 骨架：不实际连接
        return False

    def send_command(self, device_id: str, command: str) -> dict:
        """发送控制指令。"""
        return {
            "status": "skeleton",
            "protocol": "RV1109",
            "device_id": device_id,
            "command": command,
            "message": "Phase 1 骨架，MQTT 未接入",
        }


class HTTPBSBridge:
    """HTTP BS 人脸机协议桥接。

    Phase 1 骨架：仅声明接口。
    Phase 2 接入 HTTP polling 架构。
    """

    def __init__(self, base_url: str = None):
        self.base_url = base_url

    def query_face(self, member_id: str) -> dict:
        """查询人脸数据。"""
        return {
            "status": "skeleton",
            "protocol": "HTTP_BS",
            "member_id": member_id,
            "message": "Phase 1 骨架，HTTP polling 未接入",
        }

    def register_face(self, member_id: str, face_data: bytes) -> dict:
        """注册人脸数据。"""
        return {
            "status": "skeleton",
            "protocol": "HTTP_BS",
            "member_id": member_id,
            "message": "Phase 1 骨架，HTTP polling 未接入",
        }
