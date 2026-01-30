import matplotlib.pyplot as plt
import networkx as nx # type: ignore

# --------------------------
# Tree Node Class
# --------------------------
class TreeNode:
    """
    Basic binary tree node class.
    Each node has:
      - val : value (can be 0 here since we only care about placement)
      - left: left child
      - right: right child
    """
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# --------------------------
# Build binary tree from level-order array with nulls
# --------------------------
def build_tree(arr):
    """
    Convert a level-order array with None values to a binary tree.
    
    Example:
      arr = [0,0,None,0] represents:
          0
         /
        0
       /
      0

    Returns the root of the tree.
    """
    if not arr or arr[0] is None:
        return None

    # Create TreeNode instances or None for each value
    nodes = [None if val is None else TreeNode(val) for val in arr]
    
    # Link children based on index positions
    for i in range(len(arr)):
        if nodes[i] is not None:
            left_index = 2 * i + 1
            right_index = 2 * i + 2
            if left_index < len(arr):
                nodes[i].left = nodes[left_index]
            if right_index < len(arr):
                nodes[i].right = nodes[right_index]
    return nodes[0]  # Return the root node

# --------------------------
# Minimum Service Centers Algorithm
# --------------------------
def min_service_centers(root):
    """
    Compute the minimum number of service centers needed to cover all cities.
    
    Strategy:
      - DFS traversal with states:
        0 -> Not covered
        1 -> Covered (no center here)
        2 -> Has service center
      - Place service center at node if any child is not covered
      - Count and return all service center nodes
    """
    service_nodes = []  # Keep track of nodes where service centers are placed

    def dfs(node):
        """
        Recursive DFS helper function.
        Returns state of current node:
          0 -> not covered
          1 -> covered
          2 -> has service center
        """
        if not node:
            return 1  # Null nodes are considered covered

        left = dfs(node.left)    # Recurse left child
        right = dfs(node.right)  # Recurse right child

        # If any child is not covered, place service center here
        if left == 0 or right == 0:
            service_nodes.append(node)
            return 2  # Node now has a service center

        # If any child has a service center, current node is covered
        if left == 2 or right == 2:
            return 1  # Covered

        # Otherwise, node is not covered (parent may cover)
        return 0  # Not covered

    # Run DFS from root
    if dfs(root) == 0:
        # If root itself is still not covered, place a center
        service_nodes.append(root)

    return len(service_nodes), service_nodes  # Return count and actual nodes

# --------------------------
# Tree Plotting Function
# --------------------------
def plot_tree(root, service_nodes):
    """
    Visualize the binary tree using networkx and matplotlib.
    Nodes with service centers are labeled 'S' (orange).
    Other nodes labeled '0' (light blue).
    """
    G = nx.DiGraph()  # Directed graph to show parent-child edges

    pos = {}     # Positions of nodes for plotting
    labels = {}  # Labels for each node
    service_ids = set(id(node) for node in service_nodes)  # Unique IDs for service centers

    def add_edges(node, x=0, y=0, dx=1):
        """
        Recursive helper to add nodes and edges to the graph.
        Positions nodes in 2D space:
          - x: horizontal
          - y: vertical
          - dx: horizontal spacing for children
        """
        if node:
            G.add_node(id(node))
            pos[id(node)] = (x, y)
            # Label node: 'S' if it has a service center, else '0'
            labels[id(node)] = f"S" if id(node) in service_ids else "0"

            # Add left child edge
            if node.left:
                G.add_edge(id(node), id(node.left))
                add_edges(node.left, x - dx, y - 1, dx / 2)  # Recurse left

            # Add right child edge
            if node.right:
                G.add_edge(id(node), id(node.right))
                add_edges(node.right, x + dx, y - 1, dx / 2)  # Recurse right

    add_edges(root)  # Start recursion from root

    # Assign colors based on service centers
    colors = ['orange' if node in service_ids else 'lightblue' for node in G.nodes()]
    # Draw graph with labels
    nx.draw(G, pos, with_labels=True, labels=labels, node_color=colors, node_size=1000, font_size=12)
    plt.show()

# --------------------------
# Test Examples
# --------------------------
test_cases = [
    # Example 1 (original)
    [0,0,None,0,None,0,None,0,None,None,0],
    # Example 2 (larger tree)
    [0,0,0,0,None,0,0,None,None,None,None,0,0,None,0],
    # Example 3 (full binary tree with some nulls)
    [0,0,0,0,0,None,0,None,None,0,None,None,None,0,None]
]

# --------------------------
# Run all test cases
# --------------------------
for i, arr in enumerate(test_cases, 1):
    print(f"\n--- Test Case {i} ---")
    root = build_tree(arr)  # Build tree from array
    count, service_nodes = min_service_centers(root)  # Compute minimum service centers
    print("Input array:", arr)
    print("Minimum service centers required:", count)
    print("Service centers placed at nodes labeled 'S' in plot")
    plot_tree(root, service_nodes)  # Visualize tree with service centers
