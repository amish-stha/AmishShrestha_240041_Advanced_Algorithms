import sys
import math
import random
import heapq
import matplotlib.pyplot as plt
import networkx as nx

from collections import defaultdict, deque

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QGraphicsView, QGraphicsScene, QGraphicsEllipseItem,
    QGraphicsLineItem, QGraphicsTextItem, QScrollArea, QFrame, QMessageBox, QComboBox
)
from PyQt5.QtGui import QPen, QBrush, QColor, QFont, QPainter
from PyQt5.QtCore import Qt, QPointF

# ------------------------------
# DATA MODELS
# ------------------------------
class City:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.is_hub = False
        self.failed = False
        self.color = None  # for graph coloring

class Edge:
    def __init__(self, u, v, w):
        self.u = u
        self.v = v
        self.w = w
        self.vulnerable = False
        
# ------------------------------
# TREE NODE & PLOTTING HELPERS
# ------------------------------
class TreeNode:
    def __init__(self, name, left=None, right=None):
        self.name = name
        self.left = left
        self.right = right

def compute_positions(node, x=0, y=0, pos=None, level_gap=1, sibling_gap=1):
    """Recursively assign x,y positions for tree nodes."""
    if pos is None:
        pos = {}
    if node.left:
        compute_positions(node.left, x - sibling_gap, y - level_gap, pos, level_gap, sibling_gap/2)
    pos[node] = (x, y)
    if node.right:
        compute_positions(node.right, x + sibling_gap, y - level_gap, pos, level_gap, sibling_gap/2)
    return pos

def draw_tree(root):
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8,6))
    ax.axis('off')
    pos = compute_positions(root)

    # Draw edges
    for node, (x, y) in pos.items():
        if node.left:
            lx, ly = pos[node.left]
            ax.plot([x, lx], [y, ly], 'k-')
        if node.right:
            rx, ry = pos[node.right]
            ax.plot([x, rx], [y, ry], 'k-')

    # Draw nodes
    for node, (x, y) in pos.items():
        ax.text(x, y, node.name, ha='center', va='center',
                bbox=dict(facecolor='lightblue', edgecolor='black', boxstyle='round,pad=0.3'))

    plt.show()

# ------------------------------
# MAIN WINDOW
# ------------------------------
class EmergencyNetworkSimulator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Interactive Emergency Network Simulator")
        self.resize(1200, 700)

        self.cities = []
        self.edges = []
        self.scene = QGraphicsScene()

        self.view = QGraphicsView(self.scene)
        self.view.setRenderHint(QPainter.Antialiasing)

        # UI Layout
        main = QWidget()
        layout = QHBoxLayout(main)
        layout.addWidget(self.view)

        # Scrollable control panel
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        panel = QWidget()
        self.panel_layout = QVBoxLayout(panel)
        scroll.setWidget(panel)

        layout.addWidget(scroll)
        self.setCentralWidget(main)

        # Buttons
        self.info = QLabel("Status: Ready")
        self.panel_layout.addWidget(self.info)

        # Buttons
        self.add_btn("Add City", self.add_city)
        self.add_btn("Add Road", self.add_edge)
        self.add_btn("Toggle Hub", self.toggle_hub)
        self.add_btn("Mark Vulnerable Road", self.mark_vulnerable)

        # --- Dropdown + Toggle Vulnerable Edge ---
        self.edge_dropdown = QComboBox(self)
        self.panel_layout.addWidget(self.edge_dropdown)
        self.toggle_edge_btn = QPushButton("Toggle Vulnerable", self)
        self.toggle_edge_btn.clicked.connect(self.toggle_selected_edge)
        self.panel_layout.addWidget(self.toggle_edge_btn)
        self.add_btn("Compute MST", self.show_mst)
        self.add_btn("K Reliable Paths", self.show_k_paths)
         # Source City dropdown
        self.src_dropdown = QComboBox(self)
        self.panel_layout.addWidget(QLabel("Source City:"))
        self.panel_layout.addWidget(self.src_dropdown)

        # Destination City dropdown
        self.dst_dropdown = QComboBox(self)
        self.panel_layout.addWidget(QLabel("Destination City:"))
        self.panel_layout.addWidget(self.dst_dropdown)
        
        # Failure City dropdown
        self.fail_dropdown = QComboBox(self)
        self.panel_layout.addWidget(QLabel("Fail City:"))
        self.panel_layout.addWidget(self.fail_dropdown)

        self.add_btn("Simulate Failure", self.simulate_failure)
        self.add_btn("Optimize Command Tree", self.optimize_tree)
        self.add_btn("Assign Frequencies (Coloring)", self.graph_coloring)
        
    # ------------------------------
    # UI Helper
    # ------------------------------
    def toggle_selected_edge(self):
        """Toggle the selected edge's vulnerability"""
        index = self.edge_dropdown.currentIndex()
        if index < 0:  # nothing selected
            return
        edge = self.edge_dropdown.itemData(index)  # get the Edge object
        if edge is None:
            return
        edge.vulnerable = not edge.vulnerable  # flip status
        self.draw()  # redraw graph to show change

        status = "Vulnerable" if edge.vulnerable else "Restored"
        self.info.setText(f"Edge {edge.u.name} ↔ {edge.v.name} marked as {status}")
        
    def update_edge_dropdown(self):
        """Fill dropdown with all current edges"""
        self.edge_dropdown.clear()
        for e in self.edges:
            name = f"{e.u.name} ↔ {e.v.name}"
            self.edge_dropdown.addItem(name, e)  # store Edge object as data

    def update_city_dropdowns(self):
        self.src_dropdown.clear()
        self.dst_dropdown.clear()
        self.fail_dropdown.clear()

        for c in self.cities:
            self.src_dropdown.addItem(c.name, c)
            self.dst_dropdown.addItem(c.name, c)
            self.fail_dropdown.addItem(c.name, c)

    def add_btn(self, text, func):
        b = QPushButton(text)
        b.clicked.connect(func)
        self.panel_layout.addWidget(b)

    # ------------------------------
    # CITY & EDGE MANAGEMENT
    # ------------------------------
    def add_city(self):
        name = f"City{len(self.cities)+1}"
        while True:
            x = random.randint(80, 500)
            y = random.randint(80, 500)
            if all(abs(x-c.x) > 50 and abs(y-c.y) > 50 for c in self.cities):
                break
        self.cities.append(City(name, x, y))
        self.update_city_dropdowns()
        self.draw()

    def add_edge(self):
        if len(self.cities) < 2:
            return
        u, v = random.sample(self.cities, 2)
        
        # Prevent duplicate edges
        if any((e.u == u and e.v == v) or (e.u == v and e.v == u) for e in self.edges):
            return
        
        # Random weight
        w = random.randint(1, 20)
        new_edge = Edge(u, v, w)
        self.edges.append(new_edge)
        
        # Update the dropdown so this edge appears
        self.update_edge_dropdown()
        
        # Redraw graph
        self.draw()

    def toggle_hub(self):
        if not self.cities: return
        for c in self.cities:
            if not c.is_hub:
                c.is_hub = True
                break
        self.draw()

    def mark_vulnerable(self):
        for e in self.edges:
            if not e.vulnerable:
                e.vulnerable = True
                break
        self.draw()

    # ------------------------------
    # DRAWING
    # ------------------------------
    def draw(self, highlight_edges=None):
        self.scene.clear()

        # draw edges
        for e in self.edges:
            pen = QPen(Qt.black, 2)

            if hasattr(e, "in_mst") and e.in_mst:
                pen = QPen(Qt.green, 4)  # MST edges

            elif e.vulnerable:
                pen = QPen(Qt.red, 3, Qt.DashLine)

            elif highlight_edges and e in highlight_edges:
                pen = QPen(Qt.blue, 4)


            line = QGraphicsLineItem(e.u.x, e.u.y, e.v.x, e.v.y)
            line.setPen(pen)
            self.scene.addItem(line)

        # draw cities
        for c in self.cities:
            color = Qt.blue
            if c.is_hub: color = Qt.darkMagenta
            if c.failed: color = Qt.gray
            if c.color: color = c.color

            node = QGraphicsEllipseItem(c.x-10, c.y-10, 20, 20)
            node.setBrush(QBrush(color))
            self.scene.addItem(node)

            label = QGraphicsTextItem(c.name)
            label.setPos(c.x-15, c.y+10)
            self.scene.addItem(label)

    # ------------------------------
    # Q1 – MST VISUALIZATION (Prim)
    # ------------------------------
    def show_mst(self):
        if not self.cities:
            return

        # Disjoint Set (Union-Find)
        parent = {}
        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra
                return True
            return False

        for c in self.cities:
            parent[c] = c

        # Build heap of edges
        heap = []
        for e in self.edges:
            if e.u.failed or e.v.failed or e.vulnerable:
                continue
            heapq.heappush(heap, (e.w, e.u, e.v, e))

        mst = []
        while heap and len(mst) < len(self.cities) - 1:
            w, u, v, e = heapq.heappop(heap)
            if union(u, v):
                mst.append(e)

        # Mark MST edges
        for e in self.edges:
            e.in_mst = False
        for e in mst:
            e.in_mst = True

        self.draw()
        self.info.setText(f"MST built with {len(mst)} edges")

    # ------------------------------
    # Q2 – K Reliable Disjoint Paths
    # ------------------------------
    def show_k_paths(self):
        if len(self.cities) < 2: return
        # Get selected cities from dropdowns
        src_index = self.src_dropdown.currentIndex()
        dst_index = self.dst_dropdown.currentIndex()

        # Validate selection
        if src_index < 0 or dst_index < 0 or src_index == dst_index:
            QMessageBox.warning(self, "Error", "Please select two different cities")
            return

        src = self.src_dropdown.itemData(src_index)
        dst = self.dst_dropdown.itemData(dst_index)

        paths = []
        blocked_edges = set()

        def bfs(blocked):
            q = deque([(src, [src])])
            while q:
                u, path = q.popleft()
                if u.failed:
                    continue
                if u == dst:
                    return path
                for e in self.edges:
                    if e.vulnerable or e in blocked:
                        continue
                    # determine the neighbor city
                    v = e.v if e.u == u else e.u if e.v == u else None
                    if v is None:
                        continue  # skip invalid edge
                    if v.failed:
                        continue
                    if v not in path:
                        q.append((v, path + [v]))
            return None

        blocked = set()
        for _ in range(2):
            p = bfs(blocked)
            if not p: break
            paths.append(p)
            for i in range(len(p)-1):
                for e in self.edges:
                    if (e.u==p[i] and e.v==p[i+1]) or (e.v==p[i] and e.u==p[i+1]):
                        blocked.add(e)
        
        if not paths:
            QMessageBox.information(self, "Paths", "All paths are vulnerable or blocked! No path available.")
        else:
            msg = "\n".join(" → ".join(c.name for c in p) for p in paths)
            QMessageBox.information(self, "Paths", msg)

    
    # ------------------------------
    # Q3 – COMMAND TREE OPTIMIZER
    # ------------------------------

    def optimize_tree(self):
        if not self.cities:
            QMessageBox.warning(self, "Error", "No cities to build tree")
            return

        # Create sorted city names
        city_names = [c.name for c in self.cities]
        city_names.sort()

        # Recursive function to build a balanced binary tree
        def build_tree(arr):
            if not arr:
                return None
            mid = len(arr) // 2
            return TreeNode(arr[mid],
                            left=build_tree(arr[:mid]),
                            right=build_tree(arr[mid+1:]))

        root = build_tree(city_names)

        # Draw the tree in a new matplotlib window
        draw_tree(root)
        
    # ------------------------------
    # Q4 – FAILURE SIMULATION
    # ------------------------------
    def simulate_failure(self):
        index = self.fail_dropdown.currentIndex()
        if index < 0:
            QMessageBox.warning(self, "Error", "Select a city to fail")
            return

        city = self.fail_dropdown.itemData(index)
        city.failed = True
        self.draw()
        self.info.setText(f"Failure simulated: {city.name} disabled")
    # ------------------------------
    # BONUS – GRAPH COLORING
    # ------------------------------
    def graph_coloring(self):
        colors = [Qt.red, Qt.green, Qt.yellow, Qt.cyan, Qt.magenta]
        adj = defaultdict(set)
        for e in self.edges:
            adj[e.u].add(e.v)
            adj[e.v].add(e.u)

        for c in self.cities:
            used = {n.color for n in adj[c] if n.color}
            for col in colors:
                if col not in used:
                    c.color = col
                    break
        self.draw()
        self.info.setText("Graph colored (frequency assignment)")


# ------------------------------
# RUN
# ------------------------------
if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = EmergencyNetworkSimulator()
    win.show()
    sys.exit(app.exec_())
