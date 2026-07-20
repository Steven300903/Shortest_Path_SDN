import requests
import json
from config import ONOS_IP, ONOS_PORT

AUTH = ('onos', 'rocks')


def push_flow(device_id, in_port, out_port):
    url = f"http://{ONOS_IP}:{ONOS_PORT}/onos/v1/flows/{device_id}"

    flow = {
        "priority": 40000,
        "timeout": 0,
        "isPermanent": True,
        "deviceId": device_id,

        "treatment": {
            "instructions": [
                {
                    "type": "OUTPUT",
                    "port": str(out_port)
                }
            ]
        },

        "selector": {
            "criteria": [
                # IPv4 traffic (ICMP, TCP, UDP)
                {
                    "type": "ETH_TYPE",
                    "ethType": "0x0800"
                },

                # ARP traffic (WAJIB supaya ping tidak gagal)
                {
                    "type": "ETH_TYPE",
                    "ethType": "0x0806"
                },

                # in_port rule untuk switching path
                {
                    "type": "IN_PORT",
                    "port": str(in_port)
                }
            ]
        }
    }

    response = requests.post(url, auth=AUTH, json=flow)

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

    return response.status_code
