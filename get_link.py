from rest_http import get_rest
from config import ONOS_IP, ONOS_PORT

class RestLink:

    def __init__(self):

        self.src_port = []
        self.src_device = []
        self.dst_port = []
        self.dst_device = []
        self.link_bw = []
        self.link_port_speed = []

        self.linkJS = sorted(
            get_rest(
                "http://{ip}:{port}/onos/v1/links".format(
                    ip=ONOS_IP,
                    port=ONOS_PORT
                )
            )['links'],
            key=lambda k: k['src']['device']
        )

    def get_link(self):

        for link in self.linkJS:

            src_dev = link['src']['device']
            src_prt = link['src']['port']
            dst_dev = link['dst']['device']
            dst_prt = link['dst']['port']

            self.src_device.append(src_dev)
            self.src_port.append(src_prt)
            self.dst_device.append(dst_dev)
            self.dst_port.append(dst_prt)

            if "annotations" in link and "bandwidth" in link["annotations"]:
                bw = float(link["annotations"]["bandwidth"])
            else:
                bw = 1

            self.link_bw.append(bw)
            self.link_port_speed.append(0)

        return (
            self.src_device,
            self.src_port,
            self.dst_device,
            self.dst_port,
            self.link_bw,
            self.link_port_speed
        )
