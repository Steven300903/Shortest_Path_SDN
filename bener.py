from mininet.topo import Topo
from mininet.link import TCLink

class PartialMesh10Topo(Topo):

    def build(self):

        # ======================
        # Switch
        # ======================
        s1  = self.addSwitch('s1')   # S
        s2  = self.addSwitch('s2')   # A
        s3  = self.addSwitch('s3')   # B
        s4  = self.addSwitch('s4')   # C
        s5  = self.addSwitch('s5')   # D
        s6  = self.addSwitch('s6')   # E
        s7  = self.addSwitch('s7')   # F
        s8  = self.addSwitch('s8')   # G
        s9  = self.addSwitch('s9')   # H
        s10 = self.addSwitch('s10')  # I

        # ======================
        # Host
        # ======================
        h1  = self.addHost('h1')
        h2  = self.addHost('h2')
        h3  = self.addHost('h3')
        h4  = self.addHost('h4')
        h5  = self.addHost('h5')
        h6  = self.addHost('h6')
        h7  = self.addHost('h7')
        h8  = self.addHost('h8')
        h9  = self.addHost('h9')
        h10 = self.addHost('h10')

        # ======================
        # Host ke Switch
        # ======================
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

        # ==================================================
        # PARTIAL MESH TOPOLOGY
        # ==================================================

        # S-A
        self.addLink(s1, s2, cls=TCLink, bw=1)

        # S-B
        self.addLink(s1, s3, cls=TCLink, bw=5)

        # A-C
        self.addLink(s2, s4, cls=TCLink, bw=2)

        # A-B
        self.addLink(s2, s3, cls=TCLink, bw=2)

        # A-D
        self.addLink(s2, s5, cls=TCLink, bw=3)

        # B-D
        self.addLink(s3, s5, cls=TCLink, bw=2)

        # C-D
        self.addLink(s4, s5, cls=TCLink, bw=3)

        # C-E
        self.addLink(s4, s6, cls=TCLink, bw=3)

        # D-E
        self.addLink(s5, s6, cls=TCLink, bw=2)

        # D-F
        self.addLink(s5, s7, cls=TCLink, bw=2)

        # E-G
        self.addLink(s6, s8, cls=TCLink, bw=2)

        # E-H
        self.addLink(s6, s9, cls=TCLink, bw=3)

        # F-H
        self.addLink(s7, s9, cls=TCLink, bw=2)

        # F-I
        self.addLink(s7, s10, cls=TCLink, bw=3)

        # G-H
        self.addLink(s8, s9, cls=TCLink, bw=1)

        # G-I
        self.addLink(s8, s10, cls=TCLink, bw=2)

        # H-I
        self.addLink(s9, s10, cls=TCLink, bw=2)


topos = {
    'partialmesh10': PartialMesh10Topo
}
