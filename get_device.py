from rest_http import get_rest
from config import ONOS_IP, ONOS_PORT
import urllib.parse

class RestDevice:  # komunikasi Device pada REST API

    def __init__(self):
        self.dev_list = []
        self.dev_port = []

    def get_devices(self):
        # Mengambil daftar device dari ONOS
        devices = get_rest(
            "http://{ip}:{port}/onos/v1/devices".format(
                ip=ONOS_IP,
                port=ONOS_PORT
            )
        )

        # Menyimpan ID setiap device ke dalam list
        for dev_id in devices['devices']:
            self.dev_list.append(dev_id['id'])

        # Mengambil informasi port dari setiap device
        for dev_id in self.dev_list:
            dev_port = urllib.parse.quote_plus(dev_id)

            devs = get_rest(
                "http://{ip}:{port}/onos/v1/devices/{id}/ports".format(
                    ip=ONOS_IP,
                    port=ONOS_PORT,
                    id=dev_port
                )
            )

            if 'id' not in devs:
                return

            self.dev_port.append(devs)

        return self.dev_list, self.dev_port
