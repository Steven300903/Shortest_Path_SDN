from mininet.topo import Topo
from mininet.link import TCLink

class MeshTopo(Topo):
    "Topologi Full Mesh: 10 Switch + 10 Host"

    def __init__(self):
        Topo.__init__(self)

        # =====================
        # Tambahkan Switch
        # =====================
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')
        s3 = self.addSwitch('s3')
        s4 = self.addSwitch('s4')
        s5 = self.addSwitch('s5')
        s6 = self.addSwitch('s6')
        s7 = self.addSwitch('s7')
        s8 = self.addSwitch('s8')
        s9 = self.addSwitch('s9')
        s10 = self.addSwitch('s10')

        # =====================
        # Tambahkan Host
        # =====================
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')
        h4 = self.addHost('h4')
        h5 = self.addHost('h5')
        h6 = self.addHost('h6')
        h7 = self.addHost('h7')
        h8 = self.addHost('h8')
        h9 = self.addHost('h9')
        h10 = self.addHost('h10')

        # =====================
        # Hubungkan Host ke Switch
        # =====================
        self.addLink(h1, s1)
        self.addLink(h2, s2)
        self.addLink(h3, s3)
        self.addLink(h4, s4)
        self.addLink(h5, s5)
        self.addLink(h6, s6)
        self.addLink(h7, s7)
        self.addLink(h8, s8)
        self.addLink(h9, s9)
        self.addLink(h10, s10)

        # =====================
        # FULL MESH SWITCH
        # =====================

        self.addLink(s1, s2, cls=TCLink, bw=3)
        self.addLink(s1, s3, cls=TCLink, bw=4)
        self.addLink(s1, s4, cls=TCLink, bw=5)
        self.addLink(s1, s5, cls=TCLink, bw=3)
        self.addLink(s1, s6, cls=TCLink, bw=7)
        self.addLink(s1, s7, cls=TCLink, bw=4)
        self.addLink(s1, s8, cls=TCLink, bw=6)
        self.addLink(s1, s9, cls=TCLink, bw=2)
        self.addLink(s1, s10, cls=TCLink, bw=5)

        self.addLink(s2, s3, cls=TCLink, bw=8)
        self.addLink(s2, s4, cls=TCLink, bw=6)
        self.addLink(s2, s5, cls=TCLink, bw=5)
        self.addLink(s2, s6, cls=TCLink, bw=8)
        self.addLink(s2, s7, cls=TCLink, bw=3)
        self.addLink(s2, s8, cls=TCLink, bw=4)
        self.addLink(s2, s9, cls=TCLink, bw=7)
        self.addLink(s2, s10, cls=TCLink, bw=5)

        self.addLink(s3, s4, cls=TCLink, bw=4)
        self.addLink(s3, s5, cls=TCLink, bw=3)
        self.addLink(s3, s6, cls=TCLink, bw=2)
        self.addLink(s3, s7, cls=TCLink, bw=6)
        self.addLink(s3, s8, cls=TCLink, bw=8)
        self.addLink(s3, s9, cls=TCLink, bw=4)
        self.addLink(s3, s10, cls=TCLink, bw=3)

        self.addLink(s4, s5, cls=TCLink, bw=2)
        self.addLink(s4, s6, cls=TCLink, bw=5)
        self.addLink(s4, s7, cls=TCLink, bw=7)
        self.addLink(s4, s8, cls=TCLink, bw=3)
        self.addLink(s4, s9, cls=TCLink, bw=6)
        self.addLink(s4, s10, cls=TCLink, bw=8)

        self.addLink(s5, s6, cls=TCLink, bw=4)
        self.addLink(s5, s7, cls=TCLink, bw=2)
        self.addLink(s5, s8, cls=TCLink, bw=7)
        self.addLink(s5, s9, cls=TCLink, bw=5)
        self.addLink(s5, s10, cls=TCLink, bw=3)

        self.addLink(s6, s7, cls=TCLink, bw=8)
        self.addLink(s6, s8, cls=TCLink, bw=4)
        self.addLink(s6, s9, cls=TCLink, bw=6)
        self.addLink(s6, s10, cls=TCLink, bw=2)

        self.addLink(s7, s8, cls=TCLink, bw=5)
        self.addLink(s7, s9, cls=TCLink, bw=3)
        self.addLink(s7, s10, cls=TCLink, bw=7)

        self.addLink(s8, s9, cls=TCLink, bw=8)
        self.addLink(s8, s10, cls=TCLink, bw=4)

        self.addLink(s9, s10, cls=TCLink, bw=6)

# WAJIB: daftarkan topo
topos = {
    'mesh': MeshTopo
}
