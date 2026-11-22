#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import sqlite3
import pandas as pd
import time
from B_Tree import BTree  
from BPlus_Tree import BPlusTree 


# In[ ]:


# Load data from SQLite database
def load_data_from_db(db_path, table_name):
    """Load data from an SQLite database into a pandas DataFrame."""
    conn = sqlite3.connect(db_path)
    query = f"SELECT * FROM {table_name}"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


# In[ ]:


# Load Data from Movie Database (Should be in the same folder)
db_path = 'movie.sqlite'  
table_name = 'Actor'  
data = load_data_from_db(db_path, table_name)


# In[ ]:


# Create and time the B-tree insertion
btree = BTree(5)  # Initialize a B-tree with minimum degree 5
start_time = time.perf_counter()  # Start timer for B-tree insertion

# TODO: Insert each row into the B-tree
for index, row in data.iterrows():
    key = row[0]  # Use the first column as key
    value = row.to_dict()  # Store the entire row as value
    btree.insert(key, value)

end_time = time.perf_counter()  # End timer for B-tree insertion

# TODO: Calculate elapsed time for B-tree
btree_time = end_time - start_time

# In[ ]:


# Create and time the B+ tree insertion
bplus_tree = BPlusTree(5)  # Initialize a B+ tree with minimum degree 5
start_time = time.perf_counter()  # Start timer for B+ tree insertion

# TODO: Insert each row into the B+ tree
for index, row in data.iterrows():
    key = row[0]  # Use the first column as key
    value = row.to_dict()  # Store the entire row as value
    bplus_tree.insert(key, value)

end_time = time.perf_counter()  # End timer for B+ tree insertion

# TODO: Calculate elapsed time for B+ tree
bplus_tree_time = end_time - start_time

# In[ ]:


# --- Print Results ---
# TODO: Print the B-tree and its insertion time
print("=" * 50)
print("B-TREE RESULTS")
print("=" * 50)
print(f"B-tree insertion time: {btree_time:.6f} seconds")
print(f"Total keys inserted: {len(data)}")
print("\nB-Tree Structure:")
btree.print_tree()

# In[ ]:


# TODO: Print the B+ tree and its insertion time
print("\n" + "=" * 50)
print("B+ TREE RESULTS")
print("=" * 50)
print(f"B+ tree insertion time: {bplus_tree_time:.6f} seconds")
print(f"Total keys inserted: {len(data)}")
print("\nB+ Tree Structure:")
bplus_tree.print_tree()

# In[ ]:





# In[ ]:





# In[ ]:




