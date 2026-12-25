# DS310 Coursework: Data Mechanics

Homework and lab work from DS310 (Data Mechanics) at Boston University, Fall 2025. The course covers how data is stored, queried, and processed at scale: SQL, index structures, MapReduce, and NoSQL databases.

| Folder | Topic | What's inside |
|---|---|---|
| [`Lab2`](Lab2) | SQL | A sample university database used in lab |
| [`HW2`](HW2) | SQL queries | SQL queries answering questions about a movie database ([`HW_2_queries.py`](HW2/HW_2_queries.py), `movie.sqlite`) |
| [`HW4`](HW4) | Index structures | B-tree and B+ tree implementations in Python, plus a script that loads movie data from SQLite and compares how long each tree takes to insert it ([`B_Tree.py`](HW4/B_Tree.py), [`BPlus_Tree.py`](HW4/BPlus_Tree.py), [`Df_Test.py`](HW4/Df_Test.py)) |
| [`HW6`](HW6) | MapReduce | MRJob programs that analyze a social network of users and friend lists, tested on datasets from 20 to 200,000 users. See [`HW6/README.md`](HW6/README.md) for how to run them |
| [`HW7`](HW7) | MongoDB | MongoDB queries over movie, people, and Oscar collections ([`hw7_queries.py`](HW7/hw7_queries.py)) |
| [`HW8`](HW8) | Query performance | A notebook that builds a book-loan database and times SQL queries ([`Kim_Eric_HW8.ipynb`](HW8/Kim_Eric_HW8.ipynb)) |

Languages and tools: Python, SQL (SQLite), MRJob, MongoDB, pandas.
