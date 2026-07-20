from mininet.topo import Topo
from mininet.link import TCLink

class TreeTopo(Topo):
    "Topologi Tree: 7 Switch + 5 Host (Fixed BW + Queue)"

    def __init__(self):
        Topo.__init__(self)

        # =========================
        # SWITCH
        # =========================
        s1 = self.addSwitch('s1')

        s2 = self.addSwitch('s2')
        s3 = self.addSwitch('s3')

        s4 = self.addSwitch('s4')
        s5 = self.addSwitch('s5')
        s6 = self.addSwitch('s6')
        s7 = self.addSwitch('s7')

        # =========================
        # HOST
        # =========================
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')
        h4 = self.addHost('h4')
        h5 = self.addHost('h5')

        # =========================
        # LINK TREE (FIXED BW + QUEUE)
        # =========================

        # Core → Aggregation
        self.addLink(s1, s2,
                     cls=TCLink,
                     bw=18,
                     max_queue_size=10)

        self.addLink(s1, s3,
                     cls=TCLink,
                     bw=12,
                     max_queue_size=10)

        # Aggregation → Access
        self.addLink(s2, s4,
                     cls=TCLink,
                     bw=7,
                     max_queue_size=10)

        self.addLink(s2, s5,
                     cls=TCLink,
                     bw=15,
                     max_queue_size=10)

        self.addLink(s3, s6,
                     cls=TCLink,
                     bw=6,
                     max_queue_size=10)

        self.addLink(s3, s7,
                     cls=TCLink,
                     bw=20,
                     max_queue_size=10)

        # Host → Access
        self.addLink(h1, s4,
                     cls=TCLink,
                     bw=10,
                     max_queue_size=10)

        self.addLink(h2, s5,
                     cls=TCLink,
                     bw=8,
                     max_queue_size=10)

        self.addLink(h3, s6,
                     cls=TCLink,
                     bw=5,
                     max_queue_size=10)

        self.addLink(h4, s7,
                     cls=TCLink,
                     bw=14,
                     max_queue_size=10)

        # Host tambahan
        self.addLink(h5, s2,
                     cls=TCLink,
                     bw=9,
                     max_queue_size=10)


# =========================
# WAJIB: Daftarkan Topologi
# =========================
topos = {
    'tree': TreeTopo
}
