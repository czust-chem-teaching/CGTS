import argparse
parser = argparse.ArgumentParser()
parser.add_argument("name1", type=str)
parser.add_argument("name2", type=str)
args = parser.parse_args()
from collections import defaultdict

def normalize_node(node):
    """Normalize node by sorting elements and removing duplicates"""
    elements = node.split('+')
    return '+'.join(sorted(set(elements)))

def read_tree(file_path):
    """Read space-separated parent-child tree structure"""
    tree = defaultdict(list)
    with open(file_path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 2:
                parent, child = normalize_node(parts[0]), normalize_node(parts[1])
                tree[parent].append(child)
    return dict(tree)

def node_similarity(node1, node2):
    """Calculate Jaccard similarity between nodes"""
    set1 = set(node1.split('+'))
    set2 = set(node2.split('+'))
    intersection = len(set1 & set2)
    union = len(set1 | set2)
    return intersection / union if union > 0 else 0

def tree_similarity(tree1, tree2):
    """Calculate overall tree similarity score"""
    # Get all nodes from both trees
    nodes1 = set(tree1.keys()).union(*[set(children) for children in tree1.values()])
    nodes2 = set(tree2.keys()).union(*[set(children) for children in tree2.values()])
    all_nodes = nodes1 | nodes2
    
    # Calculate node-level similarities
    node_sim = 0
    for node in all_nodes:
        n1 = node if node in nodes1 else ''
        n2 = node if node in nodes2 else ''
        node_sim += node_similarity(n1, n2)
    node_sim /= len(all_nodes) if all_nodes else 1
    
    # Calculate structure similarity
    common_parents = set(tree1.keys()) & set(tree2.keys())
    struct_sim = 0
    for parent in common_parents:
        children1 = set(tree1[parent])
        children2 = set(tree2[parent])
        intersection = len(children1 & children2)
        union = len(children1 | children2)
        struct_sim += intersection / union if union > 0 else 0
    struct_sim /= len(common_parents) if common_parents else 1
    
    # Combined similarity (weighted average)
    return 0 * node_sim + 1 * struct_sim

if __name__ == "__main__":
    tree1 = read_tree(args.name1)
    tree2 = read_tree(args.name2)
    similarity = tree_similarity(tree1, tree2)
    #print(f"Tree similarity: ",args.name1,args.name2,similarity)
    print(args.name1,args.name2,similarity)

