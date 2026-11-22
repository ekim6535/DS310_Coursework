#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import pandas as pd
import sqlite3
import time


# In[ ]:


class Node:
    def __init__(self, t, leaf=False):
        self.t = t  # Minimum degree
        self.keys = []  # List of keys in the node
        self.values = []  # Corresponding values for leaf nodes
        self.children = []  # List of child nodes (for internal nodes)
        self.leaf = leaf  # Boolean flag to check if the node is a leaf, for B plus trees this is necessary
        self.parent = None  # Reference to parent node
        self.next_leaf = None  # Pointer to the next leaf node for linked leaves

        # In B plus trees, internal nodes do not hold any values, instead serve as pointers for navigating the tree


# In[ ]:


class BPlusTree:
    def __init__(self, t):
        self.root = Node(t, leaf=True)  # Root starts as a leaf node
        self.t = t

    def insert(self, key, value):
        node = self.root
        while not node.leaf:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1

            if i >= len(node.children):
                i = len(node.children) - 1  # If i is out of bounds, point to the last child
            node = node.children[i]
        
        # Add your code here
        # Hints:
        # 1. Insert the key and value into the correct position in this leaf node
        # 2. Handle overflow (if number of keys exceeds 2*t, call split_child)
        # 3. If splitting root, create a new root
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
        
        # Handle overflow by cascading splits up the tree
        current = node
        while len(current.keys) > 2 * self.t - 1:
            if current.parent is None:
                # Create a new root
                new_root = Node(self.t, leaf=False)
                new_root.children.append(current)
                current.parent = new_root
                self.root = new_root
                self.split_child(new_root, 0)
                current = new_root
            else:
                parent = current.parent
                child_index = parent.children.index(current)
                self.split_child(parent, child_index)
                current = parent

    def split_child(self, parent, index):
        """
        Split the child node at 'index' of parent.
        For B+ trees:
          - Internal nodes only store keys (no values)
          - Leaf nodes store both keys and values
        """
        node = parent.children[index]
        t = self.t
        num_keys = len(node.keys)

        # Calculate the mid index for splitting
        mid_index = num_keys // 2

        new_node = Node(t, leaf=node.leaf)  # Create a new node to hold the split values
        new_node.keys = node.keys[mid_index:]  # Second half of keys
        new_node.values = node.values[mid_index:]  # Second half of values for leaf node
        new_node.parent = parent  # Set parent of the new node
    
        if not node.leaf:
            new_node.children = node.children[mid_index:]
            for child in new_node.children:
                child.parent = new_node
            node.children = node.children[:mid_index]

        # Keep only first half in original node
        promoted_key = node.keys[mid_index]
        node.keys = node.keys[:mid_index]
        node.values = node.values[:mid_index]

        # Insert promoted key and new node into parent
        parent.children.insert(index + 1, new_node)
        parent.keys.insert(index, promoted_key)

        

    def search(self, key):
        """
        :param key: The key to search for in the B+ tree.
        :return: The value associated with the key if found, or None if not found.
        """
        node = self.root
        # Add your code here
        # Hints:
        # 1. Traverse down internal nodes using keys until you reach a leaf
        # 2. Once at a leaf, check if the key exists
        # 3. Return the value if found, otherwise return None
        while not node.leaf:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            
            if i >= len(node.children):
                i = len(node.children) - 1
            node = node.children[i]
        
        # Once at a leaf, check if the key exists
        for i in range(len(node.keys)):
            if node.keys[i] == key:
                return node.values[i]
        
        return None

    def print_tree(self, node=None, level=0):
        if node is None:
            node = self.root
        print("Level", level, ":", node.keys)
        for child in node.children:
            self.print_tree(child, level + 1)


# In[ ]:


# Example test case
# This is a very face level test to ensure your code runs, you should add more
# keys to ensure your logic is correct for more complex cases

bplus_tree = BPlusTree(2)
bplus_tree.insert(15, '21')
bplus_tree.insert(25, '31')
bplus_tree.insert(35, '41')
bplus_tree.insert(45, '10')
bplus_tree.insert(5, '33')
bplus_tree.print_tree()


# In[ ]:





# In[ ]:




