import pandas as pd
import sqlite3
import time

class Node:
    def __init__(self, t):
        self.t = t  # Minimum degree
        self.keys = []  # List of keys in the node
        self.values = []  # Corresponding values
        self.children = []  # List of child nodes
        self.parent = None  # Reference to parent node

class BTree:
    def __init__(self, t):
        self.root = Node(t)
        self.t = t

    def insert(self, key, value):
        node = self.root
        if not node.keys:
            node.keys.append(key)
            node.values.append(value)
            return
        # Add your code here
        # Hints:
        # 1. Traverse down to the correct leaf node (use while node.children)
        # 2. Insert the key in sorted order
        # 3. If the node overflows (len(node.keys) > 2*t), call split_child()
       
        while node.children:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            node = node.children[i]
        
        # Insert the key in sorted order
        inserted = False
        for i in range(len(node.keys)):
            if key < node.keys[i]:
                node.keys.insert(i, key)
                node.values.insert(i, value)
                inserted = True
                break
        
        if not inserted:
            node.keys.append(key)
            node.values.append(value)
        
        # Check if the node overflows and split if necessary, cascading up the tree
        while len(node.keys) > 2 * self.t - 1:
            if node.parent is None:
                # Create a new root
                new_root = Node(self.t)
                new_root.children.append(node)
                node.parent = new_root
                self.root = new_root
                self.split_child(new_root, 0)
                node = new_root
            else:
                parent = node.parent
                child_index = parent.children.index(node)
                self.split_child(parent, child_index)
                node = parent


    # This is a helper function designed to sort the elements in the node based on its key
    def sort(self, node):
        d = {node.keys[i]: node.values[i] for i in range(len(node.keys))}
        d = {k:v for k, v in sorted(d.items(), key=lambda item: item[0])}
        node.keys = list(d.keys())
        node.values = list(d.values())

    # This is a helper function designed to help when needing to split children of the tree
    # This should be used in your insert function
    def split_child(self, parent, index):
        """
        :param key: The parent node and index.
        :No return value:, helper function designed to aid in creating the tree.
        """
        node = parent.children[index]
        t = self.t  # Minimum degree
        num_keys = len(node.keys)

        # Determine the index to split the node
        mid_index = num_keys//2  # Think about how to calculate this

        new_node = Node(t)
        new_node.keys = node.keys[mid_index + 1:]
        new_node.values = node.values[mid_index + 1:]
        new_node.parent = parent
        
        median_key = node.keys[mid_index]
        median_value = node.values[mid_index]

        # Added case if the node also has children,
        if node.children:
            # Add your code here
            # Think about how to split children here
            # Hint: split children between node and new_node
            new_node.children = node.children[mid_index + 1:]
            for child in new_node.children:
                child.parent = new_node
            node.children = node.children[:mid_index + 1]

        # Retain the first half of keys and values in the original node
        node.keys = node.keys[:mid_index]
        node.values = node.values[:mid_index]

        # Insert the median into parent in sorted order
        inserted = False
        for i in range(len(parent.keys)):
            if median_key < parent.keys[i]:
                parent.keys.insert(i, median_key)
                parent.values.insert(i, median_value)
                parent.children.insert(i + 1, new_node)
                inserted = True
                break
        
        if not inserted:
            parent.keys.append(median_key)
            parent.values.append(median_value)
            parent.children.append(new_node)

    def _handle_overflow(self, node):
        """Handle overflow by splitting nodes up the tree as needed"""
        while len(node.keys) > 2 * self.t - 1:
            if node.parent is None:
                # Create a new root
                new_root = Node(self.t)
                new_root.children.append(node)
                node.parent = new_root
                self.root = new_root
                self.split_child(new_root, 0)
                node = new_root
            else:
                parent = node.parent
                child_index = parent.children.index(node)
                self.split_child(parent, child_index)
                node = parent
    def search(self, key):
        """
        :param key: The key to search for in the B-tree.
        :return: The value associated with the key if found, or None if not found.
        """
        node = self.root
        # Add your code here
        # Hints
        # 1. Traverse the node's keys until you find the right spot.
        # 2. If the key matches, return the value.
        # 3. If the node has children, move down.
        # 4. If no children and not found, return None.
        node = self.root
        
        while True:
            # Traverse the node's keys until you find the right spot
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            
            # If the key matches, return the value
            if i < len(node.keys) and key == node.keys[i]:
                return node.values[i]
            
            # If the node has children, move down
            if node.children:
                node = node.children[i]
            else:
                return None

    # Function used to print your results, do not edit
    def print_tree(self, node=None, level=0):
        if node is None:
            node = self.root
        print("Level", level, ":", node.keys)
        for child in node.children:
            self.print_tree(child, level + 1)

# Example test case
# This is a very face level test to ensure your code runs, you should add more
# keys to ensure your logic is correct for more complex cases

btree = BTree(2)
btree.insert(10, 'a')
btree.insert(20, 'b')
btree.insert(5, 'c')
btree.insert(6, 'd')
btree.insert(12, 'e')
btree.print_tree()
