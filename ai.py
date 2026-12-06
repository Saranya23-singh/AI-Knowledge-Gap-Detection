"""
ai.py
Local AI Learning Engine (Explainable Knowledge Gap Detection, Adaptive Selection,
AI Tutor, Personalized Practice, and Learning Roadmap Generator).

Works 100% locally without any external API keys or internet access.
"""

import random

# ---------------------------------------------------------------------------
# 1. COMPUTER SCIENCE SUBJECTS & CONCEPTS
# ---------------------------------------------------------------------------
SUBJECT_CONCEPTS = {
    "Python Programming": [
        "Variables",
        "Data Types",
        "Operators",
        "Conditions",
        "Loops",
        "Functions",
        "Lists",
        "Dictionaries",
        "Exception Handling",
        "OOP",
    ],
    "Data Structures & Algorithms": [
        "Arrays",
        "Linked Lists",
        "Stacks",
        "Queues",
        "Searching",
        "Sorting",
        "Trees",
        "Graphs",
        "Time Complexity",
    ],
    "DBMS": [
        "SQL",
        "Keys",
        "Normalization",
        "Joins",
        "Transactions",
        "ACID Properties",
        "Indexing",
    ],
    "Object-Oriented Programming": [
        "Classes and Objects",
        "Encapsulation",
        "Inheritance",
        "Polymorphism",
        "Abstraction",
    ],
    "Operating Systems": [
        "Processes",
        "Threads",
        "CPU Scheduling",
        "Deadlocks",
        "Memory Management",
        "Virtual Memory",
    ],
    "Computer Networks": [
        "OSI Model",
        "TCP/IP",
        "HTTP/HTTPS",
        "DNS",
        "IP Addressing",
        "Routing",
    ],
    "Machine Learning": [
        "Supervised Learning",
        "Unsupervised Learning",
        "Regression",
        "Classification",
        "Overfitting",
        "Train/Test Split",
        "Evaluation Metrics",
    ],
    "Artificial Intelligence": [
        "Search Algorithms",
        "Heuristics",
        "Knowledge Representation",
        "Expert Systems",
        "NLP Basics",
        "Neural Network Basics",
    ],
}

ALL_SUBJECTS = list(SUBJECT_CONCEPTS.keys())


# ---------------------------------------------------------------------------
# 2. MULTI-SUBJECT PREDEFINED QUESTION BANK (~9-11 MCQs per subject, 76 total)
# ---------------------------------------------------------------------------
QUESTION_BANK = [
    # ==================== PYTHON PROGRAMMING (11) ====================
    {
        "subject": "Python Programming",
        "concept": "Variables",
        "difficulty": "Easy",
        "question": "Which of the following is a valid Python variable name?",
        "options": ["2score", "my-var", "_total_marks", "class"],
        "answer": "_total_marks",
        "explanation": "Variable names can start with a letter or underscore `_`, cannot start with a digit, cannot use `-`, and cannot be reserved keywords like `class`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Data Types",
        "difficulty": "Medium",
        "question": "What is the data type of `(42)` without a trailing comma in Python?",
        "options": ["tuple", "list", "int", "set"],
        "answer": "int",
        "explanation": "Parentheses alone group an expression. A single-element tuple requires a trailing comma: `(42,)`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Operators",
        "difficulty": "Hard",
        "question": "What is the output of `2 ** 3 ** 2` in Python?",
        "options": ["64", "512", "12", "36"],
        "answer": "512",
        "explanation": "The exponentiation operator `**` is right-associative, so Python evaluates `3 ** 2 = 9` first, then `2 ** 9 = 512`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Conditions",
        "difficulty": "Easy",
        "question": "What is printed by:\n\nx = 15\nif x > 10:\n    print('A')\nelif x > 5:\n    print('B')\nelse:\n    print('C')",
        "options": ["A", "A and B", "B", "C"],
        "answer": "A",
        "explanation": "Once the `if x > 10` condition matches, Python skips all remaining `elif` and `else` blocks.",
    },
    {
        "subject": "Python Programming",
        "concept": "Loops",
        "difficulty": "Easy",
        "question": "What numbers does `range(5)` generate in Python?",
        "options": ["1, 2, 3, 4, 5", "0, 1, 2, 3, 4", "0, 1, 2, 3, 4, 5", "1, 2, 3, 4"],
        "answer": "0, 1, 2, 3, 4",
        "explanation": "`range(n)` starts at `0` by default and stops before `n`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Loops",
        "difficulty": "Medium",
        "question": "What is the value of `total` after this loop?\n\ntotal = 0\nfor i in range(4):\n    if i == 2:\n        continue\n    total += i",
        "options": ["6", "4", "1", "3"],
        "answer": "4",
        "explanation": "`continue` skips `i = 2`, so `total` adds `0 + 1 + 3 = 4`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Functions",
        "difficulty": "Medium",
        "question": "What does a Python function return if it finishes without executing a `return` statement?",
        "options": ["0", "False", "None", "Raises ValueError"],
        "answer": "None",
        "explanation": "Every Python function without an explicit `return` value implicitly returns `None`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Lists",
        "difficulty": "Medium",
        "question": "What is the output of:\n\na = [1, 2]\nb = a\nb.append(3)\nprint(a)",
        "options": ["[1, 2]", "[1, 2, 3]", "[3]", "TypeError"],
        "answer": "[1, 2, 3]",
        "explanation": "`b = a` copies the reference, not the list itself, so mutating `b` also mutates `a`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Dictionaries",
        "difficulty": "Easy",
        "question": "Which method safely returns a default value instead of raising KeyError when a key is missing?",
        "options": ["dict.find()", "dict.get()", "dict.fetch()", "dict.lookup()"],
        "answer": "dict.get()",
        "explanation": "`dict.get(key, default)` returns `default` (or `None`) instead of raising `KeyError`.",
    },
    {
        "subject": "Python Programming",
        "concept": "Exception Handling",
        "difficulty": "Hard",
        "question": "In a `try ... except ... else ... finally` block, when does the `else` block run?",
        "options": [
            "Only when an exception is caught",
            "Only when no exception occurs inside try",
            "Always, right after finally",
            "Python does not allow else with try",
        ],
        "answer": "Only when no exception occurs inside try",
        "explanation": "`else` runs only if `try` completes without raising any exception; `finally` always runs.",
    },
    {
        "subject": "Python Programming",
        "concept": "OOP",
        "difficulty": "Medium",
        "question": "What is the purpose of `__init__` in a Python class?",
        "options": [
            "Deletes an instance from memory",
            "Initializes attributes when a new object is created",
            "Makes a method static",
            "Converts a class into a dictionary",
        ],
        "answer": "Initializes attributes when a new object is created",
        "explanation": "`__init__` is Python's initializer method called automatically right after object creation.",
    },
    # ==================== DATA STRUCTURES & ALGORITHMS (10) ====================
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Arrays",
        "difficulty": "Easy",
        "question": "What is the time complexity of accessing an element in an array by its index `arr[i]`?",
        "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
        "answer": "O(1)",
        "explanation": "Arrays store elements in contiguous memory, allowing direct address calculation in constant `O(1)` time.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Linked Lists",
        "difficulty": "Medium",
        "question": "What is the time complexity of inserting a new node at the beginning (head) of a singly linked list?",
        "options": ["O(1)", "O(log n)", "O(n)", "O(n^2)"],
        "answer": "O(1)",
        "explanation": "Updating the new node's `next` pointer to the current head and moving `head` takes constant `O(1)` time.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Stacks",
        "difficulty": "Easy",
        "question": "Which ordering principle does a Stack follow?",
        "options": ["FIFO (First In, First Out)", "LIFO (Last In, First Out)", "Priority Order", "Random Access"],
        "answer": "LIFO (Last In, First Out)",
        "explanation": "The most recently pushed item on a Stack is always the first one popped.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Queues",
        "difficulty": "Medium",
        "question": "Which data structure is best suited for Breadth-First Search (BFS) traversal and printer job scheduling?",
        "options": ["Stack", "Queue", "Binary Search Tree", "Hash Set"],
        "answer": "Queue",
        "explanation": "Queues follow FIFO order, processing items level by level or in arrival order.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Searching",
        "difficulty": "Medium",
        "question": "What prerequisite MUST hold before running Binary Search on a list?",
        "options": [
            "The list must have unique elements",
            "The list must be sorted",
            "The list length must be a power of 2",
            "The list must be stored as a linked list",
        ],
        "answer": "The list must be sorted",
        "explanation": "Binary Search discards half the search space each step by comparing against the middle element, which only works on sorted data.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Sorting",
        "difficulty": "Hard",
        "question": "Which sorting algorithm guarantees O(n log n) worst-case time complexity?",
        "options": ["Quick Sort", "Bubble Sort", "Merge Sort", "Insertion Sort"],
        "answer": "Merge Sort",
        "explanation": "Merge Sort always splits the array in half and merges in linear time, guaranteeing `O(n log n)` even in the worst case.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Trees",
        "difficulty": "Medium",
        "question": "Which traversal of a Binary Search Tree (BST) visits all nodes in sorted ascending order?",
        "options": ["Preorder", "Inorder", "Postorder", "Level Order"],
        "answer": "Inorder",
        "explanation": "Inorder traversal visits Left → Root → Right, yielding keys in sorted ascending order for a valid BST.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Graphs",
        "difficulty": "Hard",
        "question": "Which algorithm finds shortest paths from a single source in a graph with non-negative edge weights?",
        "options": ["Dijkstra's Algorithm", "Kruskal's Algorithm", "Depth-First Search", "Topological Sort"],
        "answer": "Dijkstra's Algorithm",
        "explanation": "Dijkstra's greedy algorithm computes shortest paths when all edge weights are non-negative.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Time Complexity",
        "difficulty": "Easy",
        "question": "If a loop runs `n` times and contains an inner loop that also runs `n` times, what is its Big-O complexity?",
        "options": ["O(n)", "O(log n)", "O(n^2)", "O(2^n)"],
        "answer": "O(n^2)",
        "explanation": "Nested loops each doing `n` iterations perform `n * n = n^2` operations.",
    },
    {
        "subject": "Data Structures & Algorithms",
        "concept": "Time Complexity",
        "difficulty": "Hard",
        "question": "What is the time complexity of `T(n) = 2T(n/2) + O(n)`?",
        "options": ["O(n)", "O(n log n)", "O(log n)", "O(n^2)"],
        "answer": "O(n log n)",
        "explanation": "By Master Theorem (Case 2), `a=2, b=2, f(n)=n`, so `T(n) = O(n log n)`.",
    },
    # ==================== DBMS (9) ====================
    {
        "subject": "DBMS",
        "concept": "SQL",
        "difficulty": "Easy",
        "question": "Which SQL clause is used to filter groups created by `GROUP BY`?",
        "options": ["WHERE", "HAVING", "ORDER BY", "DISTINCT"],
        "answer": "HAVING",
        "explanation": "`WHERE` filters individual rows before grouping, whereas `HAVING` filters aggregated groups after `GROUP BY`.",
    },
    {
        "subject": "DBMS",
        "concept": "Keys",
        "difficulty": "Easy",
        "question": "Which key uniquely identifies every row in a table and cannot contain NULL values?",
        "options": ["Foreign Key", "Primary Key", "Composite Attribute", "Check Key"],
        "answer": "Primary Key",
        "explanation": "A Primary Key enforces both uniqueness and `NOT NULL` for every record in the table.",
    },
    {
        "subject": "DBMS",
        "concept": "Normalization",
        "difficulty": "Medium",
        "question": "Second Normal Form (2NF) specifically eliminates which type of dependency?",
        "options": [
            "Multivalued dependency",
            "Partial dependency on part of a composite primary key",
            "Transitive dependency between non-key attributes",
            "Join dependency",
        ],
        "answer": "Partial dependency on part of a composite primary key",
        "explanation": "A table in 1NF is in 2NF when every non-key column depends on the entire primary key, removing partial dependencies.",
    },
    {
        "subject": "DBMS",
        "concept": "Normalization",
        "difficulty": "Hard",
        "question": "A relation in 2NF has `StudentID -> DeptID` and `DeptID -> DeptName` (where `StudentID` is the primary key). Which normal form is violated?",
        "options": ["1NF", "2NF", "3NF", "None"],
        "answer": "3NF",
        "explanation": "`StudentID -> DeptID -> DeptName` is a transitive dependency between non-key attributes, which violates Third Normal Form (3NF).",
    },
    {
        "subject": "DBMS",
        "concept": "Joins",
        "difficulty": "Medium",
        "question": "What does a `LEFT JOIN` between table A and table B return?",
        "options": [
            "Only rows that match in both A and B",
            "All rows from A, with NULLs for B columns when no match exists",
            "All rows from B only",
            "The Cartesian product of A and B",
        ],
        "answer": "All rows from A, with NULLs for B columns when no match exists",
        "explanation": "`LEFT JOIN` preserves every row from the left table (`A`) and fills unmatched right-table columns with `NULL`.",
    },
    {
        "subject": "DBMS",
        "concept": "Joins",
        "difficulty": "Easy",
        "question": "Which join returns ONLY records that have matching values in both tables?",
        "options": ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "CROSS JOIN"],
        "answer": "INNER JOIN",
        "explanation": "`INNER JOIN` outputs only the intersection of rows satisfying the join condition.",
    },
    {
        "subject": "DBMS",
        "concept": "Transactions",
        "difficulty": "Medium",
        "question": "Which SQL command undoes all uncommitted changes made during the current transaction?",
        "options": ["COMMIT", "ROLLBACK", "SAVE", "TRUNCATE"],
        "answer": "ROLLBACK",
        "explanation": "`ROLLBACK` reverts changes back to the start of the transaction (or a savepoint).",
    },
    {
        "subject": "DBMS",
        "concept": "ACID Properties",
        "difficulty": "Medium",
        "question": "In ACID properties, what does 'Atomicity' guarantee?",
        "options": [
            "Concurrent transactions execute faster",
            "A transaction either completes fully or leaves the database completely unchanged",
            "Data stays encrypted on disk",
            "Primary keys remain sorted",
        ],
        "answer": "A transaction either completes fully or leaves the database completely unchanged",
        "explanation": "Atomicity means 'all or nothing' — partial transaction updates are never left behind.",
    },
    {
        "subject": "DBMS",
        "concept": "Indexing",
        "difficulty": "Hard",
        "question": "Which data structure is most commonly used by relational databases for general-purpose B-Tree/range indexes?",
        "options": ["Stack", "B+ Tree", "Adjacency Matrix", "Circular Queue"],
        "answer": "B+ Tree",
        "explanation": "B+ Trees keep all data pointers at leaf nodes linked sequentially, making both equality and range queries fast.",
    },
    {
        "subject": "DBMS",
        "concept": "ACID Properties",
        "difficulty": "Easy",
        "question": "Which ACID property ensures that once a transaction is committed, its changes survive even a power failure?",
        "options": ["Atomicity", "Consistency", "Isolation", "Durability"],
        "answer": "Durability",
        "explanation": "Durability guarantees committed data is persisted safely on non-volatile storage (via write-ahead logs).",
    },
    {
        "subject": "DBMS",
        "concept": "SQL",
        "difficulty": "Medium",
        "question": "In SQL query execution, which clause runs BEFORE `GROUP BY` to filter individual rows?",
        "options": ["HAVING", "WHERE", "ORDER BY", "LIMIT"],
        "answer": "WHERE",
        "explanation": "`WHERE` filters raw rows before grouping; `HAVING` filters groups afterward.",
    },
    # ==================== OBJECT-ORIENTED PROGRAMMING (9) ====================
    {
        "subject": "Object-Oriented Programming",
        "concept": "Classes and Objects",
        "difficulty": "Easy",
        "question": "What is the relationship between a Class and an Object?",
        "options": [
            "A class is an instance of an object",
            "A class is a blueprint and an object is an instance created from it",
            "They are identical terms",
            "Objects only exist in functional programming",
        ],
        "answer": "A class is a blueprint and an object is an instance created from it",
        "explanation": "A class defines structure and behavior; each object is a concrete instance allocated from that blueprint.",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Encapsulation",
        "difficulty": "Easy",
        "question": "Which OOP principle bundles data and methods together while restricting direct external access to internal state?",
        "options": ["Inheritance", "Encapsulation", "Polymorphism", "Overloading"],
        "answer": "Encapsulation",
        "explanation": "Encapsulation protects object state by exposing controlled getter/setter or public methods.",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Encapsulation",
        "difficulty": "Medium",
        "question": "Why should sensitive attributes like `balance` in a `BankAccount` class be kept private/protected?",
        "options": [
            "To make the code execute faster",
            "To validate updates and prevent invalid direct modifications",
            "Because Python does not allow public variables",
            "To disable inheritance",
        ],
        "answer": "To validate updates and prevent invalid direct modifications",
        "explanation": "Hiding internal attributes lets methods enforce rules (such as preventing negative withdrawals).",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Inheritance",
        "difficulty": "Easy",
        "question": "What does Inheritance enable in Object-Oriented Programming?",
        "options": [
            "A child class reuses and extends attributes and methods of a parent class",
            "Hiding implementation details using interfaces",
            "Running multiple threads simultaneously",
            "Automatically freeing unused memory",
        ],
        "answer": "A child class reuses and extends attributes and methods of a parent class",
        "explanation": "Inheritance creates an 'is-a' hierarchy so subclasses inherit shared logic without duplication.",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Inheritance",
        "difficulty": "Hard",
        "question": "What is the 'Diamond Problem' in multiple inheritance?",
        "options": [
            "Memory leak caused by circular references",
            "Ambiguity when a class inherits from two parents that share a common ancestor with the same method",
            "When an abstract class has zero methods",
            "When a constructor calls itself recursively",
        ],
        "answer": "Ambiguity when a class inherits from two parents that share a common ancestor with the same method",
        "explanation": "Languages solve this ambiguity using Method Resolution Order (C3 linearization in Python) or single class inheritance.",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Polymorphism",
        "difficulty": "Medium",
        "question": "When a subclass provides its own implementation of a method already defined in its parent class, this is called:",
        "options": ["Method Overriding", "Encapsulation", "Data Hiding", "Instantiation"],
        "answer": "Method Overriding",
        "explanation": "Method overriding lets objects respond differently to the same method call at runtime (runtime polymorphism).",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Polymorphism",
        "difficulty": "Medium",
        "question": "Which scenario best illustrates Polymorphism?",
        "options": [
            "Calling `.draw()` on a list containing `Circle`, `Square`, and `Triangle` objects",
            "Making a field private",
            "Copying a constructor",
            "Deleting unused variables",
        ],
        "answer": "Calling `.draw()` on a list containing `Circle`, `Square`, and `Triangle` objects",
        "explanation": "Different object types share a common interface (`draw()`) while executing their own behavior.",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Abstraction",
        "difficulty": "Medium",
        "question": "What is the primary goal of Abstraction in OOP?",
        "options": [
            "Exposing all internal database queries",
            "Showing essential features while hiding complex internal implementation",
            "Duplicating code across classes",
            "Preventing objects from being created",
        ],
        "answer": "Showing essential features while hiding complex internal implementation",
        "explanation": "Abstraction simplifies usage by exposing *what* an object does rather than *how* it does it internally.",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Abstraction",
        "difficulty": "Hard",
        "question": "In Python's `abc` module, what happens if a subclass fails to implement an `@abstractmethod` from its abstract base class?",
        "options": [
            "Python ignores it silently",
            "Instantiating that subclass raises a TypeError",
            "It runs the parent method twice",
            "The method becomes private",
        ],
        "answer": "Instantiating that subclass raises a TypeError",
        "explanation": "Abstract base classes enforce a contract: concrete subclasses must implement all abstract methods before instantiation.",
    },
    {
        "subject": "Object-Oriented Programming",
        "concept": "Classes and Objects",
        "difficulty": "Medium",
        "question": "If two objects `s1` and `s2` are created from the same `Student` class, what do they share vs. keep separate?",
        "options": [
            "They share method definitions and keep separate instance attributes",
            "They share identical memory addresses for all instance fields",
            "Each object compiles a different class blueprint",
            "Deleting `s1` automatically deletes `s2`",
        ],
        "answer": "They share method definitions and keep separate instance attributes",
        "explanation": "Instances of a class share class methods while storing their own independent instance attributes.",
    },
    # ==================== OPERATING SYSTEMS (9) ====================
    {
        "subject": "Operating Systems",
        "concept": "Processes",
        "difficulty": "Easy",
        "question": "What is a Process in an Operating System?",
        "options": [
            "A static file stored on disk",
            "A program currently in execution with its own address space and resources",
            "A hardware interrupt pin",
            "A type of CPU cache",
        ],
        "answer": "A program currently in execution with its own address space and resources",
        "explanation": "A program on disk is passive; once loaded and executing with a PCB and memory space, it becomes a process.",
    },
    {
        "subject": "Operating Systems",
        "concept": "Threads",
        "difficulty": "Medium",
        "question": "What do threads belonging to the SAME process share?",
        "options": [
            "Code, data/heap memory, and open files",
            "Separate registers and separate stacks only",
            "Completely isolated virtual address spaces",
            "Nothing — threads never share memory",
        ],
        "answer": "Code, data/heap memory, and open files",
        "explanation": "Threads within one process share heap/code/files, while each thread keeps its own stack and registers.",
    },
    {
        "subject": "Operating Systems",
        "concept": "CPU Scheduling",
        "difficulty": "Medium",
        "question": "Which CPU scheduling algorithm gives the minimum average waiting time for a fixed set of processes?",
        "options": ["First-Come First-Served (FCFS)", "Shortest Job First (SJF)", "Round Robin", "Random Scheduling"],
        "answer": "Shortest Job First (SJF)",
        "explanation": "Executing shorter CPU bursts first minimizes cumulative waiting time across queued jobs.",
    },
    {
        "subject": "Operating Systems",
        "concept": "CPU Scheduling",
        "difficulty": "Easy",
        "question": "Which scheduling algorithm assigns each ready process a fixed time slice (quantum) in circular order?",
        "options": ["Round Robin", "FCFS", "SJF", "Priority Non-Preemptive"],
        "answer": "Round Robin",
        "explanation": "Round Robin rotates through ready processes using a fixed time quantum, ideal for time-sharing responsiveness.",
    },
    {
        "subject": "Operating Systems",
        "concept": "Deadlocks",
        "difficulty": "Medium",
        "question": "Which of the following is NOT one of the 4 Coffman conditions required for a deadlock?",
        "options": ["Mutual Exclusion", "Hold and Wait", "Preemption", "Circular Wait"],
        "answer": "Preemption",
        "explanation": "Deadlock requires **No Preemption** (along with Mutual Exclusion, Hold and Wait, and Circular Wait).",
    },
    {
        "subject": "Operating Systems",
        "concept": "Deadlocks",
        "difficulty": "Hard",
        "question": "Banker's Algorithm is used for which deadlock strategy?",
        "options": ["Deadlock Detection", "Deadlock Avoidance", "Deadlock Recovery", "Deadlock Ignorance"],
        "answer": "Deadlock Avoidance",
        "explanation": "Banker's Algorithm checks whether granting a resource request keeps the system in a safe state before allocating.",
    },
    {
        "subject": "Operating Systems",
        "concept": "Memory Management",
        "difficulty": "Medium",
        "question": "What problem does Paging primarily eliminate?",
        "options": ["External fragmentation", "CPU starvation", "Disk wear", "Race conditions"],
        "answer": "External fragmentation",
        "explanation": "Paging divides physical memory into fixed-size frames so processes do not need contiguous physical blocks.",
    },
    {
        "subject": "Operating Systems",
        "concept": "Virtual Memory",
        "difficulty": "Easy",
        "question": "When a program accesses a memory page not currently loaded in RAM, what event occurs?",
        "options": ["Deadlock", "Page Fault", "Context Switch", "Bus Arbitration"],
        "answer": "Page Fault",
        "explanation": "The OS traps a Page Fault, loads the missing page from disk swap into a RAM frame, and resumes execution.",
    },
    {
        "subject": "Operating Systems",
        "concept": "Virtual Memory",
        "difficulty": "Hard",
        "question": "What is 'Thrashing' in Virtual Memory systems?",
        "options": [
            "Formatting a hard drive",
            "Excessive paging activity where the CPU spends more time swapping pages than executing instructions",
            "Allocating too many CPU cores to one thread",
            "Compressing RAM buffers",
        ],
        "answer": "Excessive paging activity where the CPU spends more time swapping pages than executing instructions",
        "explanation": "When active working sets exceed RAM, constant page faults collapse CPU utilization (thrashing).",
    },
    {
        "subject": "Operating Systems",
        "concept": "Memory Management",
        "difficulty": "Easy",
        "question": "Which hardware component translates virtual addresses into physical addresses quickly using a cache of recent page mappings?",
        "options": ["ALU", "TLB (Translation Lookaside Buffer)", "DMA Controller", "BIOS"],
        "answer": "TLB (Translation Lookaside Buffer)",
        "explanation": "The TLB caches recent page-table translations to avoid extra memory lookups on every access.",
    },
    # ==================== COMPUTER NETWORKS (9) ====================
    {
        "subject": "Computer Networks",
        "concept": "OSI Model",
        "difficulty": "Easy",
        "question": "Which layer of the OSI model is responsible for logical addressing (IP) and routing packets across networks?",
        "options": ["Data Link Layer", "Network Layer", "Transport Layer", "Session Layer"],
        "answer": "Network Layer",
        "explanation": "Layer 3 (Network Layer) handles IP addressing and path selection (routing).",
    },
    {
        "subject": "Computer Networks",
        "concept": "OSI Model",
        "difficulty": "Medium",
        "question": "At which OSI layer do MAC addresses and Ethernet switches primarily operate?",
        "options": ["Physical Layer (Layer 1)", "Data Link Layer (Layer 2)", "Network Layer (Layer 3)", "Transport Layer (Layer 4)"],
        "answer": "Data Link Layer (Layer 2)",
        "explanation": "The Data Link Layer frames packets and forwards them locally using physical MAC addresses.",
    },
    {
        "subject": "Computer Networks",
        "concept": "TCP/IP",
        "difficulty": "Medium",
        "question": "How does TCP differ from UDP?",
        "options": [
            "TCP is connectionless and unreliable; UDP guarantees delivery",
            "TCP provides reliable, ordered delivery via a 3-way handshake; UDP is lightweight and connectionless",
            "UDP is slower than TCP for live video streaming",
            "TCP only works on local area networks",
        ],
        "answer": "TCP provides reliable, ordered delivery via a 3-way handshake; UDP is lightweight and connectionless",
        "explanation": "TCP ensures reliability with acknowledgments and retransmissions, while UDP minimizes overhead for low-latency traffic.",
    },
    {
        "subject": "Computer Networks",
        "concept": "TCP/IP",
        "difficulty": "Hard",
        "question": "What is the correct sequence of flags in a TCP 3-way handshake?",
        "options": ["SYN → ACK → FIN", "SYN → SYN-ACK → ACK", "ACK → SYN → RST", "HELLO → SYN → ACK"],
        "answer": "SYN → SYN-ACK → ACK",
        "explanation": "Client sends `SYN`, server replies `SYN-ACK`, and client confirms with `ACK` to establish the session.",
    },
    {
        "subject": "Computer Networks",
        "concept": "HTTP/HTTPS",
        "difficulty": "Easy",
        "question": "What makes HTTPS secure compared to plain HTTP?",
        "options": [
            "HTTPS uses larger packet sizes",
            "HTTPS encrypts traffic using TLS/SSL",
            "HTTPS runs without IP addresses",
            "HTTPS disables browser caching",
        ],
        "answer": "HTTPS encrypts traffic using TLS/SSL",
        "explanation": "HTTPS wraps HTTP inside TLS/SSL encryption to protect confidentiality and integrity in transit.",
    },
    {
        "subject": "Computer Networks",
        "concept": "DNS",
        "difficulty": "Easy",
        "question": "What is the primary job of DNS (Domain Name System)?",
        "options": [
            "Assigning MAC addresses to network cards",
            "Translating human-readable domain names into IP addresses",
            "Compressing HTTP images",
            "Blocking firewall ports",
        ],
        "answer": "Translating human-readable domain names into IP addresses",
        "explanation": "DNS resolves names like `example.com` into numeric IP addresses computers route to.",
    },
    {
        "subject": "Computer Networks",
        "concept": "IP Addressing",
        "difficulty": "Medium",
        "question": "How many bits are in an IPv4 address?",
        "options": ["16 bits", "32 bits", "64 bits", "128 bits"],
        "answer": "32 bits",
        "explanation": "IPv4 uses 32 bits (four octets, e.g., `192.168.1.1`), whereas IPv6 uses 128 bits.",
    },
    {
        "subject": "Computer Networks",
        "concept": "IP Addressing",
        "difficulty": "Hard",
        "question": "In CIDR notation `192.168.1.0/24`, how many usable host addresses are available in the subnet?",
        "options": ["256", "254", "128", "24"],
        "answer": "254",
        "explanation": "A `/24` leaves 8 host bits (`2^8 = 256` addresses), minus 2 reserved (network and broadcast), leaving `254` usable hosts.",
    },
    {
        "subject": "Computer Networks",
        "concept": "Routing",
        "difficulty": "Medium",
        "question": "Which device forwards packets between different IP networks using a routing table?",
        "options": ["Hub", "Repeater", "Router", "Modem cable"],
        "answer": "Router",
        "explanation": "A router inspects destination IP addresses and forwards packets across network boundaries.",
    },
    {
        "subject": "Computer Networks",
        "concept": "HTTP/HTTPS",
        "difficulty": "Medium",
        "question": "Which HTTP status code indicates that a requested resource was not found on the server?",
        "options": ["200", "301", "404", "500"],
        "answer": "404",
        "explanation": "`404 Not Found` means the server is reachable, but the requested URL path does not exist.",
    },
    # ==================== MACHINE LEARNING (9) ====================
    {
        "subject": "Machine Learning",
        "concept": "Supervised Learning",
        "difficulty": "Easy",
        "question": "What defines Supervised Learning?",
        "options": [
            "Training on unlabeled data to discover clusters",
            "Training a model using input features paired with known target labels",
            "Learning only through random trial and error rewards",
            "Running SQL queries on datasets",
        ],
        "answer": "Training a model using input features paired with known target labels",
        "explanation": "Supervised learning maps inputs `X` to labeled outputs `y` during training.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Unsupervised Learning",
        "difficulty": "Easy",
        "question": "Which task is an example of Unsupervised Learning?",
        "options": [
            "Predicting house prices from square footage",
            "Classifying emails as spam or not spam",
            "Grouping customers into segments using K-Means clustering without labels",
            "Grading exams with an answer key",
        ],
        "answer": "Grouping customers into segments using K-Means clustering without labels",
        "explanation": "Clustering discovers hidden patterns in unlabeled data.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Regression",
        "difficulty": "Medium",
        "question": "Which problem should be solved using Regression instead of Classification?",
        "options": [
            "Detecting whether a tumor is benign or malignant",
            "Predicting tomorrow's exact temperature in Celsius",
            "Identifying a handwritten digit (0–9)",
            "Flagging fraudulent vs. normal transactions",
        ],
        "answer": "Predicting tomorrow's exact temperature in Celsius",
        "explanation": "Regression predicts continuous numerical values, while classification predicts discrete categories.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Classification",
        "difficulty": "Medium",
        "question": "Logistic Regression is primarily used for which type of Machine Learning task?",
        "options": ["Continuous regression", "Binary/multi-class classification", "Dimensionality reduction", "Association rule mining"],
        "answer": "Binary/multi-class classification",
        "explanation": "Despite its name, Logistic Regression applies a sigmoid function to predict class probabilities.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Overfitting",
        "difficulty": "Medium",
        "question": "A model achieves 99% accuracy on training data but only 58% on unseen test data. What is happening?",
        "options": ["Underfitting", "Overfitting", "Data Leakage Free", "Optimal Generalization"],
        "answer": "Overfitting",
        "explanation": "Overfitting occurs when a model memorizes training noise and fails to generalize to new data.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Overfitting",
        "difficulty": "Hard",
        "question": "Which technique directly helps reduce Overfitting in machine learning models?",
        "options": [
            "Removing the validation set",
            "Adding L1/L2 regularization or dropout",
            "Training for 10x more epochs without stopping",
            "Duplicating training rows",
        ],
        "answer": "Adding L1/L2 regularization or dropout",
        "explanation": "Regularization penalizes overly complex weights and dropout prevents co-adaptation, improving generalization.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Train/Test Split",
        "difficulty": "Easy",
        "question": "Why do we split a dataset into Training and Test sets?",
        "options": [
            "To evaluate how well the model generalizes to unseen data",
            "To double the dataset size",
            "To avoid scaling features",
            "Because models cannot read all rows at once",
        ],
        "answer": "To evaluate how well the model generalizes to unseen data",
        "explanation": "Testing on held-out data measures real generalization rather than memorization.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Evaluation Metrics",
        "difficulty": "Medium",
        "question": "For a medical disease detector where missing a positive case is very dangerous, which metric is most critical?",
        "options": ["Recall (Sensitivity)", "Training Loss", "R-squared", "Cluster Inertia"],
        "answer": "Recall (Sensitivity)",
        "explanation": "High Recall minimizes False Negatives (`TP / (TP + FN)`), ensuring sick patients are not missed.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Evaluation Metrics",
        "difficulty": "Hard",
        "question": "Why can simple Accuracy be misleading on an imbalanced dataset (e.g., 99% negative, 1% positive)?",
        "options": [
            "Accuracy requires normalized inputs",
            "A dummy model predicting only the majority class gets 99% accuracy while catching 0% of positives",
            "Accuracy cannot be computed for binary classes",
            "Accuracy only works for regression",
        ],
        "answer": "A dummy model predicting only the majority class gets 99% accuracy while catching 0% of positives",
        "explanation": "On skewed classes, Precision, Recall, and F1-score reveal true minority-class performance.",
    },
    {
        "subject": "Machine Learning",
        "concept": "Train/Test Split",
        "difficulty": "Medium",
        "question": "Why should feature scaling (like StandardScaler) be fit ONLY on the training set before transforming the test set?",
        "options": [
            "To prevent data leakage from test statistics into training",
            "Because test sets cannot contain floating-point numbers",
            "To increase training accuracy to 100%",
            "Because scikit-learn deletes test rows otherwise",
        ],
        "answer": "To prevent data leakage from test statistics into training",
        "explanation": "Computing mean/variance across the whole dataset leaks test distribution information into the model.",
    },
    # ==================== ARTIFICIAL INTELLIGENCE (9) ====================
    {
        "subject": "Artificial Intelligence",
        "concept": "Search Algorithms",
        "difficulty": "Easy",
        "question": "Which uninformed search algorithm explores nodes level-by-level and guarantees the shortest path in unweighted graphs?",
        "options": ["Depth-First Search (DFS)", "Breadth-First Search (BFS)", "Hill Climbing", "Random Walk"],
        "answer": "Breadth-First Search (BFS)",
        "explanation": "BFS expands shallowest nodes first using a queue, guaranteeing minimum-step paths when edge costs are equal.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Search Algorithms",
        "difficulty": "Hard",
        "question": "What does the A* search algorithm evaluate for each node `n`?",
        "options": ["f(n) = g(n) * h(n)", "f(n) = g(n) + h(n)", "f(n) = h(n) - g(n)", "f(n) = g(n) only"],
        "answer": "f(n) = g(n) + h(n)",
        "explanation": "A* combines actual cost from start `g(n)` plus estimated heuristic cost to goal `h(n)`.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Heuristics",
        "difficulty": "Medium",
        "question": "When is a heuristic function `h(n)` called 'admissible' in A* search?",
        "options": [
            "When it always overestimates the remaining distance",
            "When it never overestimates the true cost to reach the goal",
            "When it returns negative values",
            "When it ignores the goal state",
        ],
        "answer": "When it never overestimates the true cost to reach the goal",
        "explanation": "An admissible heuristic guarantees that A* finds an optimal lowest-cost path.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Knowledge Representation",
        "difficulty": "Medium",
        "question": "Which formalism represents objects, properties, and relationships using quantifiers like ∀ (for all) and ∃ (there exists)?",
        "options": ["Propositional Logic", "First-Order Logic (Predicate Logic)", "Confusion Matrix", "Gradient Descent"],
        "answer": "First-Order Logic (Predicate Logic)",
        "explanation": "First-Order Logic extends propositional logic with predicates, variables, and quantifiers.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Expert Systems",
        "difficulty": "Easy",
        "question": "What are the two core components of a classic rule-based Expert System?",
        "options": [
            "Compiler and Linker",
            "Knowledge Base and Inference Engine",
            "Router and Switch",
            "Tokenizer and GPU",
        ],
        "answer": "Knowledge Base and Inference Engine",
        "explanation": "The Knowledge Base stores domain facts/rules, while the Inference Engine applies rules to reach conclusions.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Expert Systems",
        "difficulty": "Medium",
        "question": "Starting from known facts and applying IF-THEN rules until a goal is reached is called:",
        "options": ["Forward Chaining", "Backward Chaining", "Backpropagation", "Tokenization"],
        "answer": "Forward Chaining",
        "explanation": "Forward chaining is data-driven reasoning from facts to conclusions; backward chaining works from goal to facts.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "NLP Basics",
        "difficulty": "Easy",
        "question": "In Natural Language Processing (NLP), what is 'Tokenization'?",
        "options": [
            "Encrypting text passwords",
            "Splitting raw text into smaller units like words or subwords",
            "Translating audio into binary",
            "Training a convolutional filter",
        ],
        "answer": "Splitting raw text into smaller units like words or subwords",
        "explanation": "Tokenization breaks sentences into discrete tokens before vectorization or model input.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Neural Network Basics",
        "difficulty": "Medium",
        "question": "Why are non-linear activation functions (like ReLU or Sigmoid) essential in neural networks?",
        "options": [
            "Without them, stacked layers collapse into a single linear transformation",
            "They convert images into SQL tables",
            "They eliminate the need for training data",
            "They guarantee zero training error",
        ],
        "answer": "Without them, stacked layers collapse into a single linear transformation",
        "explanation": "Non-linear activations allow multi-layer networks to learn complex non-linear decision boundaries.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Neural Network Basics",
        "difficulty": "Hard",
        "question": "Which algorithm computes gradients from output error backward through layers to update weights?",
        "options": ["K-Means", "Backpropagation", "A* Search", "Minimax"],
        "answer": "Backpropagation",
        "explanation": "Backpropagation uses the chain rule to propagate loss gradients back to every weight for gradient descent.",
    },
    {
        "subject": "Artificial Intelligence",
        "concept": "Heuristics",
        "difficulty": "Easy",
        "question": "Which distance metric is commonly used as an admissible heuristic on a 4-direction grid (up/down/left/right)?",
        "options": ["Manhattan Distance", "Cosine Similarity", "Hamming Weight", "Cross-Entropy"],
        "answer": "Manhattan Distance",
        "explanation": "Manhattan distance (`|dx| + |dy|`) matches minimum grid steps with no diagonals, so it never overestimates.",
    },
]

# Assign stable unique IDs so Streamlit radio keys never collide across reruns
for _idx, _q in enumerate(QUESTION_BANK, start=1):
    _q["id"] = f"q_{_idx:03d}"


# ---------------------------------------------------------------------------
# 3. CONCEPT KNOWLEDGE BASE (Tailored educational content for EVERY concept)
# ---------------------------------------------------------------------------
CONCEPT_KNOWLEDGE = {
    # --- Python Programming ---
    "Variables": {
        "simple": "A variable is a named label that stores a reference to a value in memory.",
        "detailed": "Python variables are dynamically typed—you do not declare types upfront. Names must begin with a letter or `_` and cannot match Python keywords.",
        "why_matters": "Every program relies on variables to hold inputs, intermediate calculations, and results.",
        "example": "x = 10\ny = x\nx = 20\nprint(y)  # Prints 10, because y still points to 10",
        "beginner": "Imagine putting a sticky note labeled `score` on a number `95`. If you move the note to `100`, another note `old_score` still stays on `95`.",
        "mistake": "Assuming `y = x` creates a permanent link so changing `x` later also changes `y` for numbers/strings.",
        "tip": "Use clear snake_case names like `student_score`, and avoid reserved words like `class` or `for`.",
        "study": ["Review valid identifier naming rules", "Trace variable reassignment (`y = x; x = 20`)", "Practice tuple swapping (`a, b = b, a`)"],
    },
    "Data Types": {
        "simple": "Every value in Python has a type such as `int`, `float`, `str`, `bool`, `list`, or `tuple`.",
        "detailed": "Types determine what operations are valid (`+` adds numbers or joins strings) and how Python evaluates truthiness in conditions.",
        "why_matters": "Type mismatches cause runtime `TypeError` bugs and subtle logic errors like treating `'False'` as `False`.",
        "example": "print(type((42)))   # <class 'int'>\nprint(type((42,)))  # <class 'tuple'>\nprint(bool('False'))  # True",
        "beginner": "Think of data types as containers: integers hold whole numbers, floats hold decimals, strings hold text, and tuples hold fixed bundles.",
        "mistake": "Writing `(42)` thinking it is a 1-element tuple, or expecting `bool('False')` to be `False` (any non-empty string is `True`).",
        "tip": "Always put a trailing comma in a 1-item tuple: `(42,)`.",
        "study": ["Compare `int`, `float`, `str`, `bool`, and `tuple`", "Test truthy vs. falsy values (`0`, `''`, `[]`)", "Practice `type()` checks"],
    },
    "Operators": {
        "simple": "Operators perform arithmetic, comparisons, and boolean logic on values.",
        "detailed": "Python distinguishes `/` (float division), `//` (floor integer division), `%` (modulo remainder), and `**` (right-associative exponentiation).",
        "why_matters": "Incorrect operator precedence or dividing with `/` instead of `//` often leads to off-by-one or float errors.",
        "example": "print(7 // 2)     # 3\nprint(7 % 2)      # 1\nprint(2 ** 3 ** 2)  # 512",
        "beginner": "`/` splits a pizza into exact slices (`3.5`), `//` gives whole slices (`3`), and `%` tells you the leftover slice (`1`).",
        "mistake": "Evaluating `2 ** 3 ** 2` left-to-right (`64`) instead of right-to-left (`2 ** 9 = 512`).",
        "tip": "`//` = floor quotient, `%` = remainder, `**` evaluates from right to left.",
        "study": ["Compare `/`, `//`, and `%`", "Practice operator precedence (`**`, `*`, `+`, `and`, `or`)", "Trace chained expressions"],
    },
    "Conditions": {
        "simple": "Conditional statements (`if`, `elif`, `else`) let code choose a branch based on `True` or `False` checks.",
        "detailed": "Python evaluates conditions top-to-bottom and executes ONLY the first branch that evaluates to `True`, skipping the rest.",
        "why_matters": "Decision logic controls authentication, grading, validation, and almost every real-world workflow.",
        "example": "marks = 82\nif marks >= 75:\n    print('Distinction')\nelif marks >= 50:\n    print('Pass')",
        "beginner": "Think of `if / elif / else` like a row of doors—you walk through the FIRST unlocked door and never check the doors behind it.",
        "mistake": "Putting broader conditions before narrower ones (e.g., `x > 5` before `x > 10`), causing the stricter branch to never run.",
        "tip": "Always order `if / elif` checks from most specific to most general.",
        "study": ["Trace `if / elif / else` single-branch execution", "Practice chained comparisons (`10 <= n <= 20`)", "Check truthiness in `if`"],
    },
    "Loops": {
        "simple": "Loops (`for` and `while`) repeat a block of code automatically over sequences or until a condition stops.",
        "detailed": "With `range(start, stop, step)`, Python includes `start` and stops BEFORE `stop`. `break` exits the loop completely, while `continue` skips to the next iteration.",
        "why_matters": "Loops power data processing, searching, batch calculations, and iteration across collections.",
        "example": "total = 0\nfor i in range(4):  # 0, 1, 2, 3\n    if i == 2:\n        continue\n    total += i\nprint(total)  # 4",
        "beginner": "A loop is like walking around a track: `continue` skips just this lap and starts the next, while `break` walks off the track completely.",
        "mistake": "Thinking `range(5)` includes `5`, or confusing `continue` with `break`.",
        "tip": "`range(n)` always generates `0` through `n - 1` (total `n` items).",
        "study": ["Review `for` and `while` syntax", "Trace `range(start, stop, step)` boundaries", "Practice `break` vs. `continue` code tracing"],
    },
    "Functions": {
        "simple": "A function is a reusable named block of code defined with `def` that accepts inputs and returns a result.",
        "detailed": "Functions support default parameters, local variable scope, and explicit `return` values. Without `return`, Python automatically returns `None`.",
        "why_matters": "Functions eliminate duplicate code, organize large systems, and make testing possible.",
        "example": "def add(a, b=5):\n    return a + b\n\nprint(add(3))  # 8",
        "beginner": "Think of a function like a coffee machine: parameters are beans/water going in, and `return` is the cup coming out.",
        "mistake": "Using `print()` inside a function and expecting the caller to receive that value (`res = func()` gets `None`).",
        "tip": "`print()` displays text for humans; `return` sends data back to your code.",
        "study": ["Distinguish `return` from `print()`", "Practice default arguments", "Trace local vs. global scope"],
    },
    "Lists": {
        "simple": "A list is an ordered, mutable sequence of items written inside `[ ]` brackets.",
        "detailed": "Lists allow zero-based indexing, negative indexing (`-1` for last item), slicing (`[1:3]`), and in-place mutation (`append`, `pop`).",
        "why_matters": "Lists are the most frequently used collection in Python for datasets, queues, and results.",
        "example": "a = [1, 2]\nb = a.copy()\nb.append(3)\nprint(a, b)  # [1, 2] [1, 2, 3]",
        "beginner": "A list is like a numbered shelf where you can add, remove, or swap items anytime.",
        "mistake": "Writing `b = a` expecting a separate copy—both names point to the exact same list.",
        "tip": "Use `a.copy()` or `a[:]` whenever you need an independent list copy.",
        "study": ["Practice negative indexing and slicing", "Understand list aliasing (`b = a`) vs. `.copy()`", "Trace `append()` vs. `extend()`"],
    },
    "Dictionaries": {
        "simple": "A dictionary stores fast `key: value` pairs inside curly braces `{ }`.",
        "detailed": "Dictionary keys must be unique and hashable. Iterating `for k in d:` loops over keys; `.get(key, default)` safely avoids `KeyError`.",
        "why_matters": "Dictionaries model JSON records, caches, frequency counters, and configuration maps.",
        "example": "scores = {'Ada': 95}\nprint(scores.get('Bob', 0))  # 0 (no KeyError)",
        "beginner": "Think of a dictionary like a phonebook: you look up a unique name (key) to instantly get a phone number (value).",
        "mistake": "Using `d['missing']` when a key might not exist, or assuming `for x in d:` yields values instead of keys.",
        "tip": "Use `.get(key, default)` for safe lookups and `.items()` to loop over both key and value.",
        "study": ["Practice `.get(key, default)`", "Loop using `.keys()`, `.values()`, and `.items()`", "Build a frequency counter dictionary"],
    },
    "Exception Handling": {
        "simple": "Exception handling (`try`, `except`, `else`, `finally`) catches runtime errors gracefully without crashing.",
        "detailed": "Code inside `try` is monitored; matching `except` catches errors; `else` runs only if no exception happened; `finally` always runs for cleanup.",
        "why_matters": "Real applications face bad user input, missing files, and network errors that must be handled cleanly.",
        "example": "try:\n    val = int('42')\nexcept ValueError:\n    print('Bad input')\nelse:\n    print('Parsed:', val)\nfinally:\n    print('Cleanup done')",
        "beginner": "`try` is walking a tightrope, `except` is the safety net, `else` is celebrating if you didn't fall, and `finally` is packing up afterward.",
        "mistake": "Thinking `else` runs when an error occurs (it runs ONLY when `try` succeeds without error).",
        "tip": "Order is `try → except (on error) | else (on success) → finally (always)`.",
        "study": ["Differentiate `ValueError`, `TypeError`, `KeyError`", "Trace `else` vs. `finally` execution", "Practice catching specific exceptions"],
    },
    "OOP": {
        "simple": "OOP in Python organizes code into `class` blueprints and object instances using `__init__` and `self`.",
        "detailed": "Each method takes `self` to access that specific instance's attributes, while `__init__` sets initial values upon creation.",
        "why_matters": "OOP keeps large Python codebases modular, reusable, and easy to maintain.",
        "example": "class Student:\n    def __init__(self, name):\n        self.name = name\n\ns = Student('Alex')\nprint(s.name)",
        "beginner": "A class is a cookie cutter (`Student`), `__init__` adds the name frosting when a cookie is made, and `self` means 'this specific cookie'.",
        "mistake": "Forgetting `self` in class methods or thinking `__init__` destroys objects.",
        "tip": "Always make `self` the first parameter of instance methods.",
        "study": ["Write a simple class with `__init__`", "Trace `self.attribute` across two instances", "Practice basic subclassing"],
    },
    # --- DSA ---
    "Arrays": {
        "simple": "An array stores items in contiguous memory cells accessible directly by index in O(1) time.",
        "detailed": "Because elements sit side-by-side in memory, finding `arr[i]` requires just `base_address + i * size`. Inserting in the middle takes `O(n)` due to shifting.",
        "why_matters": "Arrays are the foundation for strings, matrices, hash tables, and dynamic lists.",
        "example": "arr = [10, 20, 30, 40]\nprint(arr[2])  # O(1) direct index lookup -> 30",
        "beginner": "Imagine numbered lockers in a straight hallway—if you know locker #25, you walk straight to it without checking #1–#24.",
        "mistake": "Assuming inserting or deleting at index `0` is `O(1)` (shifting elements makes it `O(n)`).",
        "tip": "Lookup by index = `O(1)`; insert/delete at start or middle = `O(n)`.",
        "study": ["Compare random access vs. shifting cost", "Practice two-pointer array problems", "Trace array insertion/deletion"],
    },
    "Linked Lists": {
        "simple": "A linked list connects nodes using pointers (`data` + `next`), allowing O(1) insertion at the head.",
        "detailed": "Unlike arrays, linked list nodes can live anywhere in memory. However, reaching the `k`-th node takes `O(n)` traversal from `head`.",
        "why_matters": "Linked lists power stacks, queues, LRU caches, and memory allocators where frequent head/middle pointer updates happen.",
        "example": "# Insert at head in O(1):\nnew_node.next = head\nhead = new_node",
        "beginner": "Think of a treasure hunt where each clue paper tells you where the next clue is hidden.",
        "mistake": "Forgetting to link `new_node.next = head` BEFORE updating `head = new_node`, which loses the rest of the list.",
        "tip": "Always connect the new node forward BEFORE moving `head`.",
        "study": ["Draw head insertion pointer steps", "Compare Linked List vs. Array complexity", "Trace fast/slow pointer traversal"],
    },
    "Stacks": {
        "simple": "A Stack is a Last-In, First-Out (LIFO) structure supporting `push` and `pop` at one end.",
        "detailed": "Both `push` and `pop` operate at the top in `O(1)` time. Stacks are used for function call frames, undo history, and balanced parentheses checks.",
        "why_matters": "Understanding stacks explains recursion, expression parsing, and DFS traversal.",
        "example": "stack = []\nstack.append('A')\nstack.append('B')\nprint(stack.pop())  # 'B' (LIFO)",
        "beginner": "Think of a stack of cafeteria plates—you always place a plate on top and take the top plate first.",
        "mistake": "Confusing LIFO (Stack) with FIFO (Queue), or popping from an empty stack without checking.",
        "tip": "S**t**ack = **T**op in, **T**op out (LIFO).",
        "study": ["Trace `push`, `pop`, and `peek`", "Solve valid parentheses using a stack", "Relate stacks to recursion call frames"],
    },
    "Queues": {
        "simple": "A Queue is a First-In, First-Out (FIFO) structure where items enter at the rear and leave from the front.",
        "detailed": "Using `collections.deque`, both `append` (enqueue) and `popleft` (dequeue) run in `O(1)` time. Essential for BFS and task scheduling.",
        "why_matters": "Queues guarantee fair ordering in OS schedulers, message brokers, and level-order graph traversals.",
        "example": "from collections import deque\nq = deque(['Task1', 'Task2'])\nprint(q.popleft())  # 'Task1' (FIFO)",
        "beginner": "Just like a ticket counter line—the first person in line gets served first.",
        "mistake": "Using `list.pop(0)` in Python for large queues (which is `O(n)`) instead of `deque.popleft()` (`O(1)`).",
        "tip": "Queue = fair line (FIFO); use `deque` in Python.",
        "study": ["Compare Stack vs. Queue", "Trace circular queue / `deque` operations", "Review BFS using a queue"],
    },
    "Searching": {
        "simple": "Searching locates a target item using Linear Search (`O(n)`) or Binary Search (`O(log n)`).",
        "detailed": "Linear search checks items one by one on any list. Binary search repeatedly halves a **sorted** array by comparing against the midpoint.",
        "why_matters": "Binary search reduces 1,000,000 comparisons down to roughly 20 steps.",
        "example": "# Binary search step:\nmid = (low + high) // 2\nif arr[mid] < target:\n    low = mid + 1",
        "beginner": "Looking up a word in a dictionary by opening the middle page and discarding the wrong half each time.",
        "mistake": "Applying Binary Search to an unsorted array, or causing infinite loops with `low = mid` instead of `low = mid + 1`.",
        "tip": "Binary Search = **Sorted** data + `O(log n)` halving.",
        "study": ["Verify sorted prerequisite for Binary Search", "Trace `low`, `mid`, `high` boundaries", "Compare `O(n)` vs. `O(log n)`"],
    },
    "Sorting": {
        "simple": "Sorting arranges elements in order; fast comparison sorts like Merge Sort run in `O(n log n)`.",
        "detailed": "Simple sorts (Bubble, Insertion) take `O(n^2)` worst-case. Divide-and-conquer Merge Sort guarantees `O(n log n)` worst-case, while Quick Sort averages `O(n log n)` (worst-case `O(n^2)`).",
        "why_matters": "Sorting enables binary search, duplicate detection, and efficient database joins.",
        "example": "# Merge Sort splits array in half recursively:\n# Time: T(n) = 2T(n/2) + O(n) -> O(n log n)",
        "beginner": "Sorting cards in your hand (Insertion Sort) vs. splitting a giant deck into halves and merging sorted piles (Merge Sort).",
        "mistake": "Assuming Quick Sort always runs in `O(n log n)` worst-case (bad pivots degrade it to `O(n^2)`).",
        "tip": "Merge Sort = guaranteed `O(n log n)` worst-case; Quick Sort = fast average `O(n log n)`.",
        "study": ["Compare Bubble/Insertion vs. Merge/Quick Sort", "Check worst-case vs. average-case complexities", "Trace Merge Sort splitting and merging"],
    },
    "Trees": {
        "simple": "A Tree is a hierarchical structure of nodes; a Binary Search Tree (BST) keeps smaller values left and larger right.",
        "detailed": "Inorder traversal (Left → Root → Right) of a BST produces elements in sorted order. Balanced trees keep search/insert height at `O(log n)`.",
        "why_matters": "Trees power file systems, HTML DOM, database B+ Trees, and syntax parsers.",
        "example": "# BST Inorder Traversal:\ndef inorder(node):\n    if node:\n        inorder(node.left)\n        print(node.val)\n        inorder(node.right)",
        "beginner": "Think of a family tree upside down with one Root at the top branching down into children and leaves.",
        "mistake": "Mixing up Preorder (Root first), Inorder (Root middle -> sorted BST), and Postorder (Root last).",
        "tip": "**In**order puts the Root **in** the middle → sorted output for BSTs.",
        "study": ["Trace Preorder, Inorder, Postorder", "Understand BST search property", "Compare balanced vs. skewed tree height"],
    },
    "Graphs": {
        "simple": "A Graph models relationships using vertices (nodes) connected by directed or undirected edges.",
        "detailed": "Graphs are traversed via BFS (shortest unweighted paths) or DFS (cycle detection, topological sort). Dijkstra finds shortest weighted paths for non-negative weights.",
        "why_matters": "Graphs power GPS navigation, social networks, web crawlers, and dependency resolution.",
        "example": "graph = {'A': ['B', 'C'], 'B': ['D'], 'C': [], 'D': []}",
        "beginner": "Think of cities (nodes) connected by highways (edges) with distances (weights).",
        "mistake": "Forgetting a `visited` set in BFS/DFS, causing infinite loops on cyclic graphs, or using Dijkstra with negative edge weights.",
        "tip": "BFS uses a Queue; DFS uses a Stack/recursion; Dijkstra needs non-negative weights.",
        "study": ["Represent graphs with adjacency lists", "Compare BFS vs. DFS use cases", "Review Dijkstra's non-negative weight rule"],
    },
    "Time Complexity": {
        "simple": "Big-O notation measures how an algorithm's runtime grows as input size `n` increases.",
        "detailed": "We drop constants and lower-order terms: `O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n)`. Nested `n`-loops multiply (`O(n^2)`).",
        "why_matters": "Choosing an `O(n log n)` algorithm instead of `O(n^2)` can turn a 10-minute job into 10 milliseconds.",
        "example": "for i in range(n):\n    for j in range(n):  # n * n -> O(n^2)\n        pass",
        "beginner": "Big-O isn't seconds on a stopwatch—it's how fast the work grows if your data becomes 100x bigger.",
        "mistake": "Adding nested loops (`n + n`) instead of multiplying them (`n * n = O(n^2)`).",
        "tip": "Sequential loops add; nested loops multiply; halving each step is `O(log n)`.",
        "study": ["Rank Big-O growth curves", "Analyze single vs. nested loops", "Practice Master Theorem basics"],
    },
    # --- DBMS ---
    "SQL": {
        "simple": "SQL (Structured Query Language) queries, inserts, updates, and aggregates relational tables.",
        "detailed": "Evaluation order matters: `FROM` → `WHERE` (row filter) → `GROUP BY` → `HAVING` (group filter) → `SELECT` → `ORDER BY`.",
        "why_matters": "SQL is the universal language for backend analytics, reporting, and relational databases.",
        "example": "SELECT dept, COUNT(*)\nFROM employees\nWHERE salary > 50000\nGROUP BY dept\nHAVING COUNT(*) >= 3;",
        "beginner": "`WHERE` picks which ingredients enter the kitchen; `HAVING` filters the finished dishes after grouping.",
        "mistake": "Putting aggregate functions like `COUNT(*)` inside `WHERE` instead of `HAVING`.",
        "tip": "`WHERE` filters rows BEFORE `GROUP BY`; `HAVING` filters groups AFTER `GROUP BY`.",
        "study": ["Review SQL execution order", "Practice `WHERE` vs. `HAVING`", "Write `GROUP BY` queries with aggregates"],
    },
    "Keys": {
        "simple": "Database keys uniquely identify rows (Primary Key) and link tables together (Foreign Key).",
        "detailed": "A Candidate Key can uniquely identify rows; one becomes the Primary Key (unique + NOT NULL). A Foreign Key references a Primary Key in another table.",
        "why_matters": "Keys enforce entity and referential integrity so orphaned or duplicate records cannot corrupt data.",
        "example": "CREATE TABLE orders (\n  order_id INT PRIMARY KEY,\n  user_id INT REFERENCES users(id)\n);",
        "beginner": "Your National ID is a Primary Key (unique to you); writing your ID on an order form acts as a Foreign Key linking the order back to you.",
        "mistake": "Allowing `NULL` in a Primary Key or confusing Candidate Keys with Foreign Keys.",
        "tip": "Primary Key = unique + NOT NULL; Foreign Key = link to another table's Primary Key.",
        "study": ["Compare Super, Candidate, Primary, Foreign keys", "Understand referential integrity", "Practice composite keys"],
    },
    "Normalization": {
        "simple": "Normalization organizes database tables to eliminate redundant data and update anomalies.",
        "detailed": "1NF: atomic values. 2NF: no partial dependency on part of a composite key. 3NF: no transitive dependency (`A -> B -> C` between non-keys).",
        "why_matters": "Unnormalized tables waste storage and cause inconsistent edits when data is duplicated across rows.",
        "example": "-- Violates 3NF: (StudentID, DeptID, DeptName)\n-- Fix: Students(StudentID, DeptID) & Depts(DeptID, DeptName)",
        "beginner": "Instead of writing your professor's full office address on every single exam paper, keep one Professors list and just reference `ProfID`.",
        "mistake": "Confusing 2NF (partial dependency on composite key) with 3NF (transitive dependency via a non-key attribute).",
        "tip": "1NF = atomic, 2NF = whole key, 3NF = nothing but the key!",
        "study": ["Check 1NF atomic rule", "Identify partial dependencies (2NF)", "Spot transitive dependencies (3NF)"],
    },
    "Joins": {
        "simple": "SQL Joins combine rows from two or more tables based on a related column.",
        "detailed": "`INNER JOIN` keeps only matching pairs. `LEFT JOIN` keeps all left rows (filling unmatched right columns with `NULL`). `RIGHT` and `FULL` extend this.",
        "why_matters": "Normalized data lives across multiple tables, so joins reassemble complete views.",
        "example": "SELECT u.name, o.total\nFROM users u\nLEFT JOIN orders o ON u.id = o.user_id;",
        "beginner": "`INNER JOIN` is only friends who are in BOTH clubs; `LEFT JOIN` lists everyone in Club A and shows their Club B role if they have one.",
        "mistake": "Using `INNER JOIN` when you still need unmatched rows (e.g., users with zero orders need `LEFT JOIN`).",
        "tip": "Need unmatched left rows too? Use `LEFT JOIN`, not `INNER JOIN`.",
        "study": ["Draw Venn diagrams for INNER/LEFT/RIGHT/FULL joins", "Trace NULL handling in LEFT JOIN", "Practice multi-table join queries"],
    },
    "Transactions": {
        "simple": "A Transaction groups multiple SQL operations into one logical unit ending in `COMMIT` or `ROLLBACK`.",
        "detailed": "`COMMIT` saves all changes permanently; `ROLLBACK` undoes all uncommitted steps if anything fails mid-way.",
        "why_matters": "Bank transfers (debit + credit) cannot succeed halfway without corrupting balances.",
        "example": "BEGIN;\nUPDATE accounts SET bal = bal - 500 WHERE id = 1;\nUPDATE accounts SET bal = bal + 500 WHERE id = 2;\nCOMMIT;",
        "beginner": "Like putting items in a shopping cart: nothing is charged until you click Confirm (`COMMIT`), or you can Cancel (`ROLLBACK`).",
        "mistake": "Thinking `ROLLBACK` can undo a transaction that was already committed.",
        "tip": "`COMMIT` makes it permanent; `ROLLBACK` cancels uncommitted work.",
        "study": ["Trace transaction lifecycle states", "Practice `BEGIN / COMMIT / ROLLBACK`", "Review savepoints"],
    },
    "ACID Properties": {
        "simple": "ACID stands for Atomicity, Consistency, Isolation, and Durability—guarantees for reliable transactions.",
        "detailed": "Atomicity = all-or-nothing; Consistency = valid state rules preserved; Isolation = concurrent transactions don't corrupt each other; Durability = survives crashes.",
        "why_matters": "ACID ensures financial, medical, and inventory databases stay trustworthy under concurrency and power failures.",
        "example": "Atomicity: If step 2 of a bank transfer fails, step 1 automatically rolls back.",
        "beginner": "Atomicity = all or nothing; Consistency = rules always hold; Isolation = no peeking mid-work; Durability = saved permanently.",
        "mistake": "Confusing Atomicity (all-or-nothing) with Isolation (concurrent separation).",
        "tip": "**A**ll-or-nothing, **C**onstraints valid, **I**ndependent execution, **D**isk-safe.",
        "study": ["Define each letter of ACID with an example", "Relate Atomicity to `ROLLBACK`", "Understand Isolation levels briefly"],
    },
    "Indexing": {
        "simple": "An Index is a lookup structure (usually a B+ Tree) that speeds up database `SELECT` queries.",
        "detailed": "B+ Trees keep keys sorted in balanced leaf pages linked sequentially, speeding up equality and range searches while slightly slowing down `INSERT/UPDATE/DELETE`.",
        "why_matters": "Without indexes, queries scan every row (`O(n)`), crippling performance on millions of rows.",
        "example": "CREATE INDEX idx_student_email ON students(email);",
        "beginner": "An index is like the alphabetical index at the back of a textbook—you jump straight to page 214 instead of flipping every page.",
        "mistake": "Putting indexes on every column (extra indexes slow down writes and consume disk/RAM).",
        "tip": "Indexes speed up `WHERE` reads, but add overhead to `INSERT/UPDATE/DELETE` writes.",
        "study": ["Understand B+ Tree structure", "Weigh read speed vs. write overhead", "Know when composite indexes help"],
    },
    # --- OOP ---
    "Classes and Objects": {
        "simple": "A Class is a blueprint defining attributes and methods; an Object is a live instance built from that class.",
        "detailed": "Multiple objects created from the same class share method definitions while holding their own independent attribute values.",
        "why_matters": "Classes and objects map real-world entities cleanly into software components.",
        "example": "class Car:\n    def __init__(self, brand):\n        self.brand = brand\nc1 = Car('Toyota')",
        "beginner": "A Class is an architectural blueprint for a house; Objects are the actual houses built on different plots from that plan.",
        "mistake": "Confusing the class definition itself with an individual instance object.",
        "tip": "One Class blueprint → many independent Object instances.",
        "study": ["Differentiate class vs. instance", "Create two objects with distinct attributes", "Trace constructor calls"],
    },
    "Encapsulation": {
        "simple": "Encapsulation bundles data and methods inside a class and restricts direct external modification.",
        "detailed": "By marking sensitive fields private/protected and providing validated methods, objects prevent inconsistent internal states.",
        "why_matters": "Protects invariants (e.g., preventing negative bank balances) and makes refactoring internal fields safe.",
        "example": "class Account:\n    def __init__(self):\n        self.__balance = 0\n    def deposit(self, amt):\n        if amt > 0: self.__balance += amt",
        "beginner": "Think of a capsule pill or car dashboard—you press the gas pedal instead of manually injecting fuel into cylinders.",
        "mistake": "Thinking encapsulation just means putting variables in a class without restricting/validating access.",
        "tip": "Encapsulation = **Data + Methods + Controlled Access**.",
        "study": ["Understand public, protected `_`, private `__`", "Write validated setter/getter methods", "Explain why direct field edits are risky"],
    },
    "Inheritance": {
        "simple": "Inheritance allows a child class (subclass) to reuse and extend attributes and methods from a parent class.",
        "detailed": "Models an 'is-a' relationship (`Dog` is an `Animal`). Multiple inheritance can cause ambiguity (Diamond Problem), resolved via Method Resolution Order (MRO).",
        "why_matters": "Avoids duplicating shared code across related classes.",
        "example": "class Animal:\n    def speak(self): print('Sound')\nclass Dog(Animal):\n    pass\nDog().speak()  # 'Sound'",
        "beginner": "Just like children inherit traits from parents while adding their own skills.",
        "mistake": "Using inheritance for 'has-a' relationships (e.g., `Car` inheriting from `Engine` instead of containing an `Engine`).",
        "tip": "Use Inheritance for **is-a**; use Composition for **has-a**.",
        "study": ["Practice `class Child(Parent):` and `super()`", "Contrast inheritance vs. composition", "Review Diamond Problem & MRO"],
    },
    "Polymorphism": {
        "simple": "Polymorphism lets different classes respond to the same method name in their own specific way.",
        "detailed": "Method overriding in subclasses lets caller code invoke `.draw()` or `.area()` uniformly without `if/else` type checks.",
        "why_matters": "Makes code extensible—new shapes or payment types plug in without modifying caller logic.",
        "example": "for shape in [Circle(), Square()]:\n    shape.draw()  # Each draws differently",
        "beginner": "Pressing the 'Play' button works on music, video, and games—same action, different behavior underneath.",
        "mistake": "Confusing method overriding (runtime polymorphism in child class) with method overloading (same name, different params).",
        "tip": "**Poly** (many) + **morph** (forms) = one interface, many implementations.",
        "study": ["Write a parent method overridden by two subclasses", "Compare overriding vs. overloading", "Loop over mixed subclass objects"],
    },
    "Abstraction": {
        "simple": "Abstraction hides complex internal details and exposes only essential interfaces to the user.",
        "detailed": "Abstract classes and interfaces define *what* methods a class must provide without forcing callers to know *how* they work internally.",
        "why_matters": "Reduces cognitive load and lets teams swap implementations cleanly.",
        "example": "from abc import ABC, abstractmethod\nclass Payment(ABC):\n    @abstractmethod\n    def pay(self, amount): pass",
        "beginner": "When driving, you only use the steering wheel and brakes—you don't need to understand fuel combustion physics.",
        "mistake": "Trying to instantiate an abstract class directly (raises `TypeError` in Python's `abc` module).",
        "tip": "Abstraction hides complexity (**what** it does); Encapsulation protects state (**how** data is guarded).",
        "study": ["Create an ABC with `@abstractmethod`", "Verify concrete subclasses implement all abstract methods", "Compare Abstraction vs. Encapsulation"],
    },
    # --- Operating Systems ---
    "Processes": {
        "simple": "A Process is an active program in execution with its own isolated memory space and Process Control Block (PCB).",
        "detailed": "Processes transition through New, Ready, Running, Waiting, and Terminated states. Switching processes requires saving/loading full memory context.",
        "why_matters": "Process isolation prevents one crashing app from corrupting another app's memory.",
        "example": "Program (on disk) -> OS loads code + PCB + address space -> Running Process",
        "beginner": "A recipe book on a shelf is a Program; actually cooking in your own kitchen with your own ingredients is a Process.",
        "mistake": "Using 'program' and 'process' interchangeably—a program is passive code, while a process is live execution.",
        "tip": "Program = passive file; Process = live execution + own memory.",
        "study": ["Trace the 5 process states", "Review what a PCB stores", "Compare process vs. program"],
    },
    "Threads": {
        "simple": "A Thread is a lightweight unit of execution inside a process that shares memory with sibling threads.",
        "detailed": "Threads in the same process share code, heap, and open files, while each thread keeps its own stack and CPU registers, making context switches faster than processes.",
        "why_matters": "Threads keep UIs responsive while downloading data or running parallel computations.",
        "example": "Browser Process -> Thread 1 (UI render), Thread 2 (Network download), Thread 3 (Audio)",
        "beginner": "If a Process is a kitchen, Threads are multiple chefs working in that SAME kitchen sharing the fridge and stove.",
        "mistake": "Thinking threads have completely separate heap memory or separate address spaces.",
        "tip": "Threads share **Heap & Code**, but keep private **Stack & Registers**.",
        "study": ["List shared vs. private thread resources", "Compare Process vs. Thread context switch cost", "Understand basic race condition risks"],
    },
    "CPU Scheduling": {
        "simple": "CPU Scheduling decides which ready process gets the CPU next to maximize throughput and fairness.",
        "detailed": "FCFS runs in arrival order; SJF minimizes average waiting time; Round Robin gives each process a fair fixed time quantum.",
        "why_matters": "Poor scheduling causes laggy user interfaces and starvation of long/low-priority tasks.",
        "example": "Round Robin (Quantum = 4ms): P1 runs 4ms -> P2 runs 4ms -> P3 runs 4ms -> repeat",
        "beginner": "Like an ER triage nurse or turn-based game timer deciding who gets attention next.",
        "mistake": "Thinking FCFS gives the lowest average waiting time (long jobs block short ones—the convoy effect; SJF is optimal).",
        "tip": "SJF = lowest avg wait; Round Robin = fair time quantum.",
        "study": ["Compare FCFS, SJF, and Round Robin", "Compute turnaround and waiting time", "Understand starvation and aging"],
    },
    "Deadlocks": {
        "simple": "A Deadlock happens when processes block forever waiting on resources held by each other.",
        "detailed": "All 4 Coffman conditions must hold simultaneously: Mutual Exclusion, Hold & Wait, No Preemption, and Circular Wait. Banker's Algorithm avoids deadlocks via safe-state checks.",
        "why_matters": "Deadlocks freeze servers, databases, and multithreaded apps until restarted.",
        "example": "Thread A holds Lock 1 & wants Lock 2; Thread B holds Lock 2 & wants Lock 1 -> Deadlock!",
        "beginner": "Two cars meet nose-to-nose on a one-lane bridge and neither driver agrees to reverse.",
        "mistake": "Listing 'Preemption' as a deadlock condition (it is **No Preemption**!).",
        "tip": "Break ANY 1 of the 4 Coffman conditions (e.g., always lock in global order) to prevent deadlock.",
        "study": ["Memorize all 4 Coffman conditions", "Trace Banker's safe-state check", "Learn how lock ordering breaks Circular Wait"],
    },
    "Memory Management": {
        "simple": "Memory Management allocates RAM to processes safely and efficiently using techniques like Paging.",
        "detailed": "Contiguous allocation suffers from external fragmentation (tiny unusable gaps). Paging splits RAM into fixed-size frames and logical memory into pages to eliminate external fragmentation.",
        "why_matters": "Allows many large applications to coexist in limited physical RAM.",
        "example": "Logical Address (Page # + Offset) -> Page Table -> Physical Address (Frame # + Offset)",
        "beginner": "Instead of parking a bus only in one giant spot, Paging lets you break cargo into standard boxes that fit any free shelf.",
        "mistake": "Confusing internal fragmentation (wasted space inside an allocated block) with external fragmentation (gaps between blocks).",
        "tip": "Paging eliminates **External** fragmentation using fixed-size frames.",
        "study": ["Contrast internal vs. external fragmentation", "Trace logical-to-physical page translation", "Understand TLB caching"],
    },
    "Virtual Memory": {
        "simple": "Virtual Memory lets programs use more memory than physical RAM by swapping pages to and from disk.",
        "detailed": "Accessing a page not in RAM triggers a Page Fault so the OS loads it. If RAM is severely oversubscribed, constant swapping causes Thrashing.",
        "why_matters": "Provides isolated memory per process and prevents immediate out-of-memory crashes.",
        "example": "Page not in RAM -> Page Fault trap -> OS loads page from swap disk -> Instruction retries",
        "beginner": "Your desk (RAM) only holds a few textbooks; Virtual Memory keeps extra books in your backpack (disk) and swaps them as needed.",
        "mistake": "Thinking a Page Fault is a program crash—it is a normal OS event unless Thrashing occurs.",
        "tip": "Page Fault = normal fetch from disk; Thrashing = swapping nonstop.",
        "study": ["Trace Page Fault handling steps", "Compare FIFO vs. LRU page replacement", "Understand Thrashing and working sets"],
    },
    # --- Computer Networks ---
    "OSI Model": {
        "simple": "The 7-layer OSI model breaks network communication into clear responsibilities from Physical bits to Applications.",
        "detailed": "Layer 1 Physical (bits), Layer 2 Data Link (MAC frames/switches), Layer 3 Network (IP/routers), Layer 4 Transport (TCP/UDP ports), Layers 5–7 Session/Presentation/Application.",
        "why_matters": "Gives engineers a shared language to diagnose where a network failure occurs.",
        "example": "Layer 7: HTTP | Layer 4: TCP | Layer 3: IP | Layer 2: Ethernet MAC | Layer 1: Cables/Wi-Fi",
        "beginner": "Like mailing a package: you write the letter (App), pack it (Transport), write the city address (Network), and put it on a truck (Data Link).",
        "mistake": "Mixing up Layer 2 (MAC addresses & switches) with Layer 3 (IP addresses & routers).",
        "tip": "**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way (Layers 1 → 7).",
        "study": ["Map MAC/Switch to Layer 2 and IP/Router to Layer 3", "Match protocols to layers (HTTP, TCP, IP, Ethernet)", "Trace encapsulation"],
    },
    "TCP/IP": {
        "simple": "TCP provides reliable, ordered delivery via a 3-way handshake, while UDP provides fast connectionless packets.",
        "detailed": "TCP establishes connections with `SYN → SYN-ACK → ACK`, numbers packets, and retransmits lost ones. UDP skips handshakes for speed.",
        "why_matters": "Web pages and file downloads need TCP reliability; video calls and gaming prefer UDP's low latency.",
        "example": "Client --SYN--> Server\nClient <-SYN-ACK- Server\nClient --ACK--> Server",
        "beginner": "TCP is registered mail requiring a signature; UDP is tossing postcards—faster, but a card might get lost.",
        "mistake": "Assuming UDP is broken because it doesn't guarantee delivery—it intentionally trades reliability for speed.",
        "tip": "TCP = reliable (`SYN → SYN-ACK → ACK`); UDP = fast & connectionless.",
        "study": ["Trace TCP 3-way handshake", "Compare TCP vs. UDP real-world apps", "Understand port numbers"],
    },
    "HTTP/HTTPS": {
        "simple": "HTTP transfers web requests and responses; HTTPS adds TLS/SSL encryption for security.",
        "detailed": "HTTPS authenticates servers with digital certificates and encrypts payloads so attackers on Wi-Fi cannot read or tamper with data.",
        "why_matters": "Protects passwords, session tokens, and personal data on the open web.",
        "example": "HTTP (Port 80): Plaintext -> Readable by sniffers\nHTTPS (Port 443): TLS Encrypted -> Protected",
        "beginner": "HTTP is sending a postcard anyone on the route can read; HTTPS puts it inside a locked armored box.",
        "mistake": "Thinking HTTPS protects against bad backend code or hides which domain you visited (it encrypts payload/URLs, not the IP/SNI).",
        "tip": "HTTPS = **HTTP + TLS encryption** (Port 443).",
        "study": ["Review GET/POST methods and status codes (200, 404, 500)", "Understand how TLS encryption works", "Check HTTP vs. HTTPS ports"],
    },
    "DNS": {
        "simple": "DNS translates human-friendly domain names like `google.com` into numeric IP addresses.",
        "detailed": "When you enter a URL, your OS checks local cache and queries recursive/root/TLD/authoritative DNS servers to fetch the IP address.",
        "why_matters": "Without DNS, users would have to memorize IP addresses like `142.250.190.78` for every website.",
        "example": "Browser asks DNS: 'What is the IP of example.com?' -> DNS replies: '93.184.216.34'",
        "beginner": "DNS is the internet's contact list—you tap a friend's name, and the phone dials their number.",
        "mistake": "Thinking DNS transfers website HTML content itself—it only returns the IP address to connect to.",
        "tip": "DNS = Internet Phonebook (Domain Name → IP Address).",
        "study": ["Trace recursive DNS resolution steps", "Understand A, AAAA, and CNAME records", "See how DNS caching speeds up browsing"],
    },
    "IP Addressing": {
        "simple": "An IP address identifies a device on a network; IPv4 uses 32 bits and CIDR (`/24`) defines subnet size.",
        "detailed": "A `/24` IPv4 subnet reserves 24 bits for the network and 8 bits for hosts (`2^8 - 2 = 254` usable hosts after network and broadcast addresses).",
        "why_matters": "Subnetting divides networks cleanly, conserves IP space, and improves security.",
        "example": "192.168.1.0/24 -> Network: .0 | Usable: .1 to .254 (254 hosts) | Broadcast: .255",
        "beginner": "Think of the network prefix as the street name (`192.168.1.`) and the host bits as house numbers (`.1` to `.254`).",
        "mistake": "Forgetting to subtract 2 (network ID and broadcast address) when counting usable hosts (`2^h - 2`).",
        "tip": "IPv4 = 32 bits; usable hosts in `/n` = `2^(32-n) - 2`.",
        "study": ["Convert IPv4 octets to binary", "Practice `/24`, `/25`, `/26` subnet host counts", "Distinguish IPv4 (32-bit) vs. IPv6 (128-bit)"],
    },
    "Routing": {
        "simple": "Routing selects the path packets take across interconnected networks using routers and routing tables.",
        "detailed": "Unlike Layer 2 switches that forward locally by MAC address, Layer 3 routers inspect destination IP addresses and consult longest-prefix matches.",
        "why_matters": "Enables global internet connectivity across millions of independent networks.",
        "example": "Packet dest 8.8.8.8 -> Router checks routing table -> Forwards to next-hop ISP gateway",
        "beginner": "A router is like an airport hub directing travelers onto connecting flights toward their final destination city.",
        "mistake": "Confusing switches (same LAN, MAC-based) with routers (between networks, IP-based).",
        "tip": "Switch = inside one LAN (MAC); Router = between networks (IP).",
        "study": ["Compare Router vs. Switch", "Read a simple routing table", "Overview static vs. dynamic routing (OSPF/BGP)"],
    },
    # --- Machine Learning ---
    "Supervised Learning": {
        "simple": "Supervised Learning trains models on labeled examples `(input X, known answer y)` to predict future outcomes.",
        "detailed": "Includes Regression (continuous numbers) and Classification (discrete categories). The model minimizes error against true labels during training.",
        "why_matters": "Powers spam filters, credit scoring, medical diagnosis, and price forecasting.",
        "example": "Input: [1400 sq ft, 3 beds] -> Label: $280,000 -> Model learns price mapping",
        "beginner": "Like studying flashcards that have questions on the front and answers on the back.",
        "mistake": "Thinking supervised learning works without labeled target answers.",
        "tip": "**Supervised** = Teacher provides labeled answers `(X, y)`.",
        "study": ["Identify labeled vs. unlabeled datasets", "Separate Regression vs. Classification tasks", "Trace training loss minimization"],
    },
    "Unsupervised Learning": {
        "simple": "Unsupervised Learning finds structure, groups, or patterns in data that has NO target labels.",
        "detailed": "Common techniques include K-Means clustering (grouping similar points) and PCA (compressing high-dimensional features).",
        "why_matters": "Useful for customer segmentation, anomaly detection, and exploratory data discovery.",
        "example": "Customer ages + spending -> K-Means finds 3 natural shopper groups automatically",
        "beginner": "Like sorting a pile of mixed buttons by color and size without anyone telling you the category names.",
        "mistake": "Expecting unsupervised models to output accuracy against ground-truth labels they weren't trained on.",
        "tip": "**Unsupervised** = No labels (`X` only); discover hidden clusters.",
        "study": ["Practice K-Means clustering intuition", "Compare Supervised vs. Unsupervised", "Explore anomaly detection examples"],
    },
    "Regression": {
        "simple": "Regression predicts continuous numerical values like price, temperature, or delivery time.",
        "detailed": "Linear regression fits a line/plane `y = wx + b` minimizing Mean Squared Error (MSE) between predicted and actual values.",
        "why_matters": "Essential whenever the answer is a real-valued number rather than a category.",
        "example": "predicted_score = 5.2 * hours_studied + 40",
        "beginner": "Drawing the best straight line through scatter dots on a graph so you can guess future numbers.",
        "mistake": "Using Logistic Regression for continuous prices (Logistic Regression is for classification!).",
        "tip": "Regression = **Real numbers** (prices, scores, temperatures).",
        "study": ["Understand Linear Regression weights & bias", "Review MSE and RMSE error metrics", "Spot Regression vs. Classification problems"],
    },
    "Classification": {
        "simple": "Classification predicts discrete category labels such as Spam/Not Spam or Benign/Malignant.",
        "detailed": "Algorithms like Logistic Regression, Decision Trees, and SVMs output class probabilities or boundaries separating categories.",
        "why_matters": "Drives fraud detection, image recognition, sentiment analysis, and medical screening.",
        "example": "Logistic Regression outputs P(Spam) = 0.91 -> Predicts 'Spam'",
        "beginner": "Sorting incoming mail into labeled bins: 'Bills', 'Personal', or 'Spam'.",
        "mistake": "Being fooled by the name 'Logistic Regression'—it is a classification algorithm, not continuous regression.",
        "tip": "Classification = **Discrete Categories**.",
        "study": ["Understand Logistic Regression & decision boundaries", "Compare binary vs. multi-class classification", "Interpret predicted probabilities"],
    },
    "Overfitting": {
        "simple": "Overfitting happens when a model memorizes training data noise and performs poorly on new unseen data.",
        "detailed": "Signs: very high training accuracy (e.g., 99%) and much lower test accuracy (e.g., 58%). Fixed via regularization (L1/L2), dropout, simpler models, or more data.",
        "why_matters": "An overfit model fails completely when deployed to real users.",
        "example": "Train Acc: 99% | Test Acc: 58% -> High Variance (Overfitting)",
        "beginner": "Like memorizing exact practice-test question numbers instead of understanding the topic—any reworded exam question stumps you.",
        "mistake": "Training longer and longer only looking at training loss while ignoring validation performance.",
        "tip": "High Train + Low Test = **Overfitting**; fix with regularization or more data.",
        "study": ["Compare Underfitting vs. Overfitting symptoms", "Learn how L1/L2 regularization works", "Practice early stopping"],
    },
    "Train/Test Split": {
        "simple": "Train/Test Split reserves a separate portion of data to honestly evaluate generalization on unseen examples.",
        "detailed": "Common splits are 80% Train / 20% Test (or Train/Validation/Test). Preprocessing scalers must be fit ONLY on training data to prevent leakage.",
        "why_matters": "Without a held-out test set, you cannot tell if a model memorized or actually learned.",
        "example": "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)",
        "beginner": "Teachers keep final exam questions locked away until test day so they measure real understanding, not memorization.",
        "mistake": "Scaling or fitting encoders on the whole dataset before splitting (causes data leakage).",
        "tip": "Always split FIRST, then fit scalers only on `X_train`.",
        "study": ["Practice 80/20 Train/Test splitting", "Understand Train vs. Validation vs. Test", "Avoid data leakage"],
    },
    "Evaluation Metrics": {
        "simple": "Evaluation Metrics measure model quality beyond simple accuracy—especially Precision, Recall, and F1-score.",
        "detailed": "On imbalanced datasets (e.g., 99% healthy, 1% disease), predicting all healthy yields 99% accuracy but 0% Recall. Precision checks false alarms; Recall checks missed positives.",
        "why_matters": "Choosing the wrong metric can deploy a useless model in critical domains like healthcare or fraud.",
        "example": "Precision = TP / (TP + FP)\nRecall = TP / (TP + FN)\nF1 = 2 * (P * R) / (P + R)",
        "beginner": "Precision asks 'When I sound the alarm, am I right?' Recall asks 'Did I catch all the real emergencies?'",
        "mistake": "Relying only on Accuracy when classes are heavily imbalanced.",
        "tip": "Missing positives hurts most? Maximize **Recall**. False alarms hurt most? Maximize **Precision**.",
        "study": ["Read a Confusion Matrix (TP, FP, FN, TN)", "Compute Precision, Recall, F1", "Spot imbalanced accuracy traps"],
    },
    # --- Artificial Intelligence ---
    "Search Algorithms": {
        "simple": "AI Search Algorithms explore state spaces to find valid or optimal paths from a start state to a goal.",
        "detailed": "BFS guarantees shortest unweighted paths; DFS uses minimal memory; A* combines path cost `g(n)` and heuristic `h(n)` via `f(n) = g(n) + h(n)`.",
        "why_matters": "Search powers route planning, puzzle solving, robotics navigation, and game AI.",
        "example": "A* total priority: f(n) = g(n) + h(n)  # cost_so_far + estimated_remaining",
        "beginner": "Exploring a maze systematically: BFS checks all nearby rooms first, while A* uses a compass pointing toward the exit.",
        "mistake": "Confusing BFS (shortest unweighted path, high memory) with DFS (deep path first, not guaranteed shortest).",
        "tip": "BFS = shortest unweighted; A* = `g(n) + h(n)` optimal informed search.",
        "study": ["Compare BFS, DFS, and A*", "Trace `f(n) = g(n) + h(n)`", "Check completeness and optimality"],
    },
    "Heuristics": {
        "simple": "A Heuristic `h(n)` estimates the remaining cost from a state `n` to the goal to guide informed search.",
        "detailed": "A heuristic is **admissible** if it never overestimates the true remaining cost, guaranteeing that A* finds the optimal path.",
        "why_matters": "Good heuristics prune millions of hopeless search branches.",
        "example": "Straight-line (Euclidean) distance on a map never overestimates road distance -> admissible!",
        "beginner": "An educated guess—like estimating crow-flies distance toward a destination city so you don't drive the wrong way.",
        "mistake": "Thinking an admissible heuristic is allowed to overestimate slightly (overestimating can make A* miss the shortest path!).",
        "tip": "Admissible = **Never overestimates** (`h(n) <= true_cost`).",
        "study": ["Test Manhattan vs. Euclidean heuristics", "Verify admissibility condition", "See how better heuristics reduce expanded nodes"],
    },
    "Knowledge Representation": {
        "simple": "Knowledge Representation encodes real-world facts, objects, and rules so an AI system can reason logically.",
        "detailed": "Propositional logic handles whole statements; First-Order Logic (FOL) adds predicates, variables, and quantifiers (`∀`, `∃`) to express general rules.",
        "why_matters": "Allows AI systems to infer new facts and explain why a conclusion holds.",
        "example": "FOL: ∀x (Student(x) ∧ Studies(x) → Improves(x))",
        "beginner": "Translating messy English sentences into clean math-like statements a computer can check.",
        "mistake": "Trying to represent general 'all/some' rules in plain Propositional Logic instead of First-Order Logic.",
        "tip": "Need `∀` (for all) or `∃` (there exists)? Use **First-Order Logic**.",
        "study": ["Compare Propositional vs. First-Order Logic", "Write rules with `∀` and `∃`", "Explore semantic networks & knowledge graphs"],
    },
    "Expert Systems": {
        "simple": "An Expert System emulates human specialist decisions using a Knowledge Base and an Inference Engine.",
        "detailed": "Facts and IF-THEN rules live in the Knowledge Base. The Inference Engine applies Forward Chaining (data-driven) or Backward Chaining (goal-driven).",
        "why_matters": "Classic explainable AI used in medical triage, fault diagnostics, and rule-driven recommendations.",
        "example": "Rule: IF Accuracy < 50% THEN Flag Knowledge Gap & Recommend Tutor",
        "beginner": "Like a smart diagnostic flowchart: facts go into a rule book, and the engine follows matching rules to an answer.",
        "mistake": "Mixing up Forward Chaining (facts → conclusion) with Backward Chaining (goal → check supporting facts).",
        "tip": "Expert System = **Knowledge Base + Inference Engine**.",
        "study": ["Identify Knowledge Base vs. Inference Engine", "Trace Forward vs. Backward Chaining", "Write 3 IF-THEN diagnostic rules"],
    },
    "NLP Basics": {
        "simple": "NLP enables computers to process and understand human text, starting with steps like Tokenization.",
        "detailed": "Raw text is cleaned, tokenized into words/subwords, normalized (lowercasing/lemmatization), and mapped into numerical embeddings or vectors.",
        "why_matters": "Underpins chatbots, search engines, translation, and document summarization.",
        "example": "'AI detects gaps!' -> Tokens: ['AI', 'detects', 'gaps', '!']",
        "beginner": "Before reading a sentence, a computer chops it into puzzle pieces called tokens.",
        "mistake": "Feeding raw variable-length text straight into math layers without tokenizing and vectorizing first.",
        "tip": "**Tokenization** is the very first step: splitting text into tokens.",
        "study": ["Trace tokenization and stopword removal", "Understand Bag-of-Words vs. embeddings", "Explore sentiment classification"],
    },
    "Neural Network Basics": {
        "simple": "Neural Networks learn patterns through weighted layers, non-linear activations, and backpropagation.",
        "detailed": "Inputs multiply by weights, pass through non-linear activations (like ReLU) so stacked layers can learn curved boundaries, and update via Backpropagation.",
        "why_matters": "Forms the core of deep learning, computer vision, and modern language models.",
        "example": "y_pred = ReLU(W * x + b)  # Forward pass -> Loss -> Backpropagation updates W, b",
        "beginner": "Like tuning knobs (`weights`) after every mistake (`backpropagation`) until the machine gets predictions right.",
        "mistake": "Thinking deeper linear layers without activations add power (linear * linear = still linear!).",
        "tip": "Non-linear activations give power; **Backpropagation** teaches the weights.",
        "study": ["Trace Forward Pass vs. Backpropagation", "Understand why ReLU/Sigmoid are required", "Review Gradient Descent updates"],
    },
}


# ---------------------------------------------------------------------------
# 4. EXPLAINABLE KNOWLEDGE GAP & MASTERY ENGINE
# ---------------------------------------------------------------------------
DIFFICULTY_WEIGHT = {"Easy": 1.0, "Medium": 1.3, "Hard": 1.6}


def classify_mastery(score):
    """Classify numeric mastery score into Strong, Needs Practice, or Knowledge Gap."""
    if score is None:
        return "Not Assessed"
    if score >= 75:
        return "Strong"
    if score >= 50:
        return "Needs Practice"
    return "Knowledge Gap"


def calculate_mastery(concept_responses):
    """
    Compute explainable Knowledge Score for a concept:
      Knowledge Score = 70% Quiz Accuracy + 20% Difficulty Performance + 10% Attempt/Improvement Factor

    Returns None mastery and 'Not Assessed' when there are zero responses so
    untested concepts never appear as misleading 0% gaps.
    """
    if not concept_responses:
        return {
            "attempted": 0,
            "correct": 0,
            "accuracy": None,
            "difficulty_score": None,
            "improvement_factor": None,
            "mastery": None,
            "status": "Not Assessed",
            "missed_by_difficulty": {"Easy": 0, "Medium": 0, "Hard": 0},
            "reason": "Not yet assessed in a quiz or practice session.",
        }

    total = len(concept_responses)
    correct = sum(1 for r in concept_responses if r["is_correct"])
    accuracy_pct = (correct / total) * 100.0

    # 20% Difficulty-weighted accuracy
    weighted_total = 0.0
    weighted_correct = 0.0
    missed = {"Easy": 0, "Medium": 0, "Hard": 0}

    for r in concept_responses:
        diff = r.get("difficulty") or "Medium"
        if diff not in DIFFICULTY_WEIGHT:
            diff = "Medium"
        w = DIFFICULTY_WEIGHT[diff]
        weighted_total += w
        if r["is_correct"]:
            weighted_correct += w
        else:
            missed[diff] += 1

    diff_pct = (weighted_correct / weighted_total) * 100.0 if weighted_total > 0 else accuracy_pct

    # 10% Improvement / Attempt consistency factor
    recent_slice = concept_responses[-2:]
    recent_acc = (sum(1 for r in recent_slice if r["is_correct"]) / len(recent_slice)) * 100.0
    attempt_confidence = min(total / 3.0, 1.0) * 100.0
    improvement_factor = 0.6 * recent_acc + 0.4 * attempt_confidence

    mastery = round(0.70 * accuracy_pct + 0.20 * diff_pct + 0.10 * improvement_factor, 1)
    mastery = max(0.0, min(100.0, mastery))
    status = classify_mastery(mastery)

    # Build human-readable reason explaining WHY this classification occurred
    incorrect_count = total - correct
    if incorrect_count == 0:
        reason = f"All {total} answered correctly across attempts."
    else:
        missed_parts = [
            f"{cnt} {lvl}" for lvl, cnt in missed.items() if cnt > 0
        ]
        detail = ", ".join(missed_parts)
        if status == "Knowledge Gap":
            extra = " (including Easy-level fundamentals)" if missed["Easy"] > 0 else ""
            reason = f"{incorrect_count} incorrect answer(s) [{detail}]{extra}."
        elif status == "Needs Practice":
            reason = f"{incorrect_count} missed [{detail}]; close to Strong (75%) threshold."
        else:
            reason = f"High overall accuracy ({round(accuracy_pct, 1)}%), with {incorrect_count} minor miss [{detail}]."

    return {
        "attempted": total,
        "correct": correct,
        "accuracy": round(accuracy_pct, 1),
        "difficulty_score": round(diff_pct, 1),
        "improvement_factor": round(improvement_factor, 1),
        "mastery": mastery,
        "status": status,
        "missed_by_difficulty": missed,
        "reason": reason,
    }


def detect_knowledge_gaps(responses, subject_filter=None):
    """
    Analyze all recorded responses across subjects and concepts.
    Separates assessed concepts from unassessed ('Not Assessed') concepts.
    """
    grouped = {}
    for r in responses:
        key = (r.get("subject", "Python Programming"), r["concept"])
        grouped.setdefault(key, []).append(r)

    assessed = []
    not_assessed = []

    target_subjects = (
        [subject_filter]
        if subject_filter and subject_filter != "All Subjects"
        else ALL_SUBJECTS
    )

    for subj in target_subjects:
        for concept in SUBJECT_CONCEPTS.get(subj, []):
            c_responses = grouped.get((subj, concept), [])
            metrics = calculate_mastery(c_responses)
            entry = {"subject": subj, "concept": concept, **metrics}
            if metrics["status"] == "Not Assessed":
                not_assessed.append(entry)
            else:
                assessed.append(entry)

    # Sort assessed weakest-first
    assessed.sort(key=lambda item: (item["mastery"], -item["attempted"]))

    gaps = [c for c in assessed if c["status"] == "Knowledge Gap"]
    needs_practice = [c for c in assessed if c["status"] == "Needs Practice"]
    strong = [c for c in assessed if c["status"] == "Strong"]

    # Subject-level summary across ALL_SUBJECTS
    subject_summary = []
    for subj in ALL_SUBJECTS:
        subj_resp = [r for r in responses if r.get("subject") == subj]
        if not subj_resp:
            subject_summary.append(
                {
                    "subject": subj,
                    "attempted": 0,
                    "correct": 0,
                    "mastery": None,
                    "status": "Not Assessed",
                }
            )
        else:
            subj_assessed = [
                c for c in assessed if c["subject"] == subj
            ]
            # If subject_filter was active, compute directly from subj_resp
            if subj_assessed:
                avg_mastery = round(
                    sum(c["mastery"] for c in subj_assessed) / len(subj_assessed), 1
                )
            else:
                avg_mastery = calculate_mastery(subj_resp)["mastery"]
            subject_summary.append(
                {
                    "subject": subj,
                    "attempted": len(subj_resp),
                    "correct": sum(1 for r in subj_resp if r["is_correct"]),
                    "mastery": avg_mastery,
                    "status": classify_mastery(avg_mastery),
                }
            )

    # Difficulty breakdown
    difficulty_summary = {}
    for lvl in ["Easy", "Medium", "Hard"]:
        lvl_resp = [r for r in responses if (r.get("difficulty") or "Medium") == lvl]
        if lvl_resp:
            acc = round((sum(1 for r in lvl_resp if r["is_correct"]) / len(lvl_resp)) * 100, 1)
            difficulty_summary[lvl] = {"attempted": len(lvl_resp), "accuracy": acc}
        else:
            difficulty_summary[lvl] = {"attempted": 0, "accuracy": None}

    return {
        "assessed": assessed,
        "not_assessed": not_assessed,
        "gaps": gaps,
        "needs_practice": needs_practice,
        "strong": strong,
        "subject_summary": subject_summary,
        "difficulty_summary": difficulty_summary,
    }


def recommend_next_topic(gap_report_or_results):
    """Pick the single highest-priority topic and concrete next action."""
    gap_report = (
        detect_knowledge_gaps(gap_report_or_results)
        if isinstance(gap_report_or_results, list)
        else gap_report_or_results
    )
    if gap_report["gaps"]:
        top = gap_report["gaps"][0]
        return {
            "subject": top["subject"],
            "concept": top["concept"],
            "mastery": top["mastery"],
            "status": top["status"],
            "action": (
                f"Your weakest area is **{top['subject']} → {top['concept']}** "
                f"({top['mastery']}% mastery). Review it in **AI Tutor** and complete a focused 5-question practice test."
            ),
        }

    if gap_report["needs_practice"]:
        top = gap_report["needs_practice"][0]
        return {
            "subject": top["subject"],
            "concept": top["concept"],
            "mastery": top["mastery"],
            "status": top["status"],
            "action": (
                f"**{top['subject']} → {top['concept']}** is at {top['mastery']}% (Needs Practice). "
                "Complete a quick practice test to push it above 75% Strong mastery."
            ),
        }

    if gap_report["not_assessed"]:
        nxt = gap_report["not_assessed"][0]
        return {
            "subject": nxt["subject"],
            "concept": nxt["concept"],
            "mastery": None,
            "status": "Not Assessed",
            "action": (
                f"All assessed concepts are Strong! Next recommended frontier: take an adaptive assessment in **{nxt['subject']}**."
            ),
        }

    return {
        "subject": "All Subjects",
        "concept": "Mixed Review",
        "mastery": 100.0,
        "status": "Strong",
        "action": "Outstanding work—every CS concept assessed so far is Strong! Try a mixed practice review.",
    }


def get_learning_insight(responses, gap_report):
    """Generate a dynamic AI Learning Insight directly from the student's stored performance."""
    if not responses:
        return (
            "No assessment data recorded yet. Take your first adaptive assessment to unlock "
            "personalized difficulty insights and cross-subject gap detection."
        )

    assessed_subjects = [
        s for s in gap_report["subject_summary"] if s["mastery"] is not None
    ]
    diff_sum = gap_report["difficulty_summary"]

    # Insight 1: Cross-subject gap comparison if >= 2 subjects assessed
    if len(assessed_subjects) >= 2:
        best_subj = max(assessed_subjects, key=lambda s: s["mastery"])
        worst_subj = min(assessed_subjects, key=lambda s: s["mastery"])
        diff_gap = round(best_subj["mastery"] - worst_subj["mastery"], 1)
        if diff_gap >= 10:
            weakest_in_subj = [
                c for c in gap_report["assessed"] if c["subject"] == worst_subj["subject"]
            ]
            top_topic = weakest_in_subj[0]["concept"] if weakest_in_subj else "core concepts"
            return (
                f"Your **{best_subj['subject']}** mastery is **{best_subj['mastery']}%**, "
                f"while **{worst_subj['subject']}** is **{diff_gap}% lower** ({worst_subj['mastery']}%). "
                f"**{top_topic}** is currently your highest-priority topic."
            )

    # Insight 2: Difficulty drop-off analysis (Easy vs Hard/Medium)
    easy_acc = diff_sum["Easy"]["accuracy"]
    hard_acc = diff_sum["Hard"]["accuracy"]
    med_acc = diff_sum["Medium"]["accuracy"]

    if easy_acc is not None and hard_acc is not None and (easy_acc - hard_acc) >= 20:
        return (
            f"You perform well on **Easy** questions (**{easy_acc}%**), but accuracy drops to "
            f"**{hard_acc}%** on **Hard** questions. Focus on application-level tracing and edge cases."
        )

    if easy_acc is not None and med_acc is not None and (easy_acc - med_acc) >= 20:
        return (
            f"Your foundational accuracy on **Easy** questions is **{easy_acc}%**, while **Medium** "
            f"questions drop to **{med_acc}%**. Practice multi-step concepts to bridge the gap."
        )

    # Insight 3: Weakest concept or overall strong momentum
    if gap_report["gaps"]:
        top_gap = gap_report["gaps"][0]
        return (
            f"**{top_gap['subject']} → {top_gap['concept']}** is flagged as a Knowledge Gap "
            f"({top_gap['mastery']}%): {top_gap['reason']}"
        )

    if gap_report["needs_practice"]:
        np_item = gap_report["needs_practice"][0]
        return (
            f"You have no critical Knowledge Gaps! Pushing **{np_item['concept']}** from "
            f"{np_item['mastery']}% to 75%+ will raise your overall mastery."
        )

    overall_acc = round(
        (sum(1 for r in responses if r["is_correct"]) / len(responses)) * 100, 1
    )
    return (
        f"Consistent performance across {len(gap_report['assessed'])} assessed concepts "
        f"({overall_acc}% raw accuracy). Try assessing another CS subject to broaden coverage."
    )


# ---------------------------------------------------------------------------
# 5. AI TUTOR, ADAPTIVE PRACTICE & PERSONALIZED ROADMAP
# ---------------------------------------------------------------------------
def _find_practice_question(subject, concept):
    """Pick a concept-specific MCQ from QUESTION_BANK for AI Tutor quick practice."""
    exact = [
        q
        for q in QUESTION_BANK
        if q["subject"] == subject and q["concept"] == concept
    ]
    if exact:
        return random.choice(exact)
    by_concept = [q for q in QUESTION_BANK if q["concept"] == concept]
    if by_concept:
        return random.choice(by_concept)
    by_subject = [q for q in QUESTION_BANK if q["subject"] == subject]
    if by_subject:
        return random.choice(by_subject)
    return random.choice(QUESTION_BANK)


CODE_SUBJECTS = {
    "Python Programming",
    "Data Structures & Algorithms",
    "Object-Oriented Programming",
}
CODE_CONCEPTS = {
    "SQL",
    "Keys",
    "Joins",
    "Transactions",
    "Indexing",
    "Regression",
    "Train/Test Split",
    "Evaluation Metrics",
    "Neural Network Basics",
}


def explain_concept(subject, concept, mode="explain", mastery_info=None):
    """
    Local AI Tutor supporting 5 distinct interactive actions without any external API:
      - 'explain': CONCEPT OVERVIEW, DETAILED EXPLANATION, EXAMPLE, CODE EXAMPLE (when appropriate),
                   COMMON MISTAKE, EXAM TIP, QUICK CHECK
      - 'example': Focused example / code snippet
      - 'beginner': Jargon-free beginner analogy + overview
      - 'mistakes': Common misconception & how to avoid it
      - 'practice_question': Returns a single interactive MCQ dict for this concept
    """
    info = CONCEPT_KNOWLEDGE.get(concept)
    if info is None:
        info = {
            "simple": f"{concept} is a foundational concept in {subject}.",
            "detailed": f"Understanding {concept} strengthens problem-solving across {subject}.",
            "why_matters": f"Frequently tested in {subject} exams and technical interviews.",
            "example": f"Review a concrete {concept} scenario in {subject}.",
            "beginner": f"Think of {concept} as one core building block of {subject}.",
            "mistake": f"Skipping fundamentals of {concept} before attempting harder questions.",
            "tip": f"Practice one small {concept} problem step by step.",
            "study": [f"Review {concept} definitions", f"Practice {concept} questions"],
        }

    pq = _find_practice_question(subject, concept)
    if mode == "practice_question":
        return pq

    has_code = (subject in CODE_SUBJECTS) or (concept in CODE_CONCEPTS)
    code_lang = "sql" if subject == "DBMS" else "python"

    mastery_line = ""
    if mastery_info and mastery_info.get("mastery") is not None:
        mastery_line = (
            f"**Your Current Status:** {mastery_info['mastery']}% ({mastery_info['status']}) — "
            f"{mastery_info['reason']}\n\n"
        )

    if mode == "example":
        example_block = (
            f"```{code_lang}\n{info['example']}\n```"
            if has_code
            else f"> {info['example']}"
        )
        return (
            f"### EXAMPLE: {subject} → {concept}\n\n"
            f"{mastery_line}"
            f"{example_block}\n\n"
            f"**Real-World Analogy:** {info['beginner']}\n\n"
            f"**Why This Matters:** {info['why_matters']}"
        )

    if mode == "beginner":
        return (
            f"### BEGINNER EXPLANATION: {subject} → {concept}\n\n"
            f"{mastery_line}"
            f"**Think of it like this:** {info['beginner']}\n\n"
            f"**In plain words:** {info['simple']}\n\n"
            f"**Exam Tip:** {info['tip']}"
        )

    if mode == "mistakes":
        return (
            f"### COMMON MISTAKES: {subject} → {concept}\n\n"
            f"{mastery_line}"
            f"**Common Mistake:** {info['mistake']}\n\n"
            f"**Exam Tip to Avoid It:** {info['tip']}\n\n"
            f"**Why It Matters:** {info['why_matters']}"
        )

    # Full structured 'explain' response
    sections = [
        f"### {subject} → {concept}",
    ]
    if mastery_line:
        sections.append(mastery_line.strip())

    sections.append(f"**CONCEPT OVERVIEW**\n{info['simple']} {info['why_matters']}")
    sections.append(f"**DETAILED EXPLANATION**\n{info['detailed']}")
    sections.append(f"**EXAMPLE**\n{info['beginner']}")

    if has_code:
        sections.append(f"**CODE EXAMPLE**\n```{code_lang}\n{info['example']}\n```")
    else:
        sections.append(f"**SCENARIO TRACE**\n`{info['example']}`")

    sections.append(f"**COMMON MISTAKE**\n{info['mistake']}")
    sections.append(f"**EXAM TIP**\n{info['tip']}")
    sections.append(
        f"**QUICK CHECK**\n{pq['question']}\n"
        + "\n".join(f"- {opt}" for opt in pq["options"])
    )
    return "\n\n".join(sections)


def _preferred_difficulties_for_concept(difficulty_setting, mastery_val):
    """Return ordered difficulty preference list based on chosen mode and mastery."""
    if difficulty_setting in ("Easy", "Medium", "Hard"):
        if difficulty_setting == "Easy":
            return ["Easy", "Medium", "Hard"]
        if difficulty_setting == "Hard":
            return ["Hard", "Medium", "Easy"]
        return ["Medium", "Easy", "Hard"]

    # Adaptive difficulty selection based on current mastery
    if mastery_val is None:
        return ["Medium", "Easy", "Hard"]
    if mastery_val < 50:
        return ["Easy", "Medium", "Hard"]
    if mastery_val < 75:
        return ["Medium", "Easy", "Hard"]
    return ["Hard", "Medium", "Easy"]


def generate_practice_test(
    question_bank,
    student_results,
    subject="All Subjects",
    mode="Recommended for Me",
    difficulty="Adaptive",
    num_questions=5,
    focus_concept=None,
):
    """
    Generate a non-duplicate, randomized practice test from the local question bank:
      - 'Recommended for Me': 70% Knowledge Gaps, 20% Needs Practice, 10% Strong revision
        (or a balanced subject test if insufficient student history exists).
      - 'Specific Concept': prioritizes questions on focus_concept, topping up from same subject if needed.
      - 'Mixed Practice': samples across different concepts in the selected subject(s).
    """
    gap_report = detect_knowledge_gaps(student_results)
    subj_pool = [
        q
        for q in question_bank
        if subject == "All Subjects" or q["subject"] == subject
    ]
    if not subj_pool:
        subj_pool = list(question_bank)

    mastery_lookup = {
        (c["subject"], c["concept"]): c["mastery"] for c in gap_report["assessed"]
    }

    selected = []
    used_ids = set()

    def pick_from_pool(candidates, quota, target_diff=None):
        """Pick up to `quota` random unique questions respecting difficulty preference."""
        if quota <= 0 or not candidates:
            return
        shuffled = list(candidates)
        random.shuffle(shuffled)

        if target_diff and target_diff != "Adaptive":
            diff_order = _preferred_difficulties_for_concept(target_diff, None)
        else:
            diff_order = ["Medium", "Easy", "Hard"]

        picked = 0
        for d in diff_order:
            for q in shuffled:
                if picked >= quota or len(selected) >= num_questions:
                    return
                qid = q.get("id", q["question"])
                if q["difficulty"] == d and qid not in used_ids:
                    selected.append(q)
                    used_ids.add(qid)
                    picked += 1

    # Filter assessed groups to active subject scope
    scope_filter = lambda c: subject == "All Subjects" or c["subject"] == subject
    gaps = [c for c in gap_report["gaps"] if scope_filter(c)]
    needs = [c for c in gap_report["needs_practice"] if scope_filter(c)]
    strong = [c for c in gap_report["strong"] if scope_filter(c)]

    note = ""
    targeted_labels = []

    if mode == "Specific Concept" and focus_concept:
        exact = [q for q in subj_pool if q["concept"] == focus_concept]
        m_val = mastery_lookup.get((subject, focus_concept))
        pref_diff = (
            difficulty
            if difficulty != "Adaptive"
            else _preferred_difficulties_for_concept("Adaptive", m_val)[0]
        )
        pick_from_pool(exact, num_questions, pref_diff)
        targeted_labels = [focus_concept]
        if len(selected) < num_questions:
            note = (
                f"Included all {len(selected)} available **{focus_concept}** question(s) "
                f"plus related **{subject}** concepts to complete {num_questions} questions."
            )
    elif mode == "Recommended for Me" and (gaps or needs):
        # 70% Knowledge Gaps, 20% Needs Practice, 10% Strong revision
        gap_quota = max(1, round(num_questions * 0.70)) if gaps else 0
        np_quota = max(1, round(num_questions * 0.20)) if needs else 0
        strong_quota = max(0, num_questions - gap_quota - np_quota) if strong else 0

        if gaps:
            gap_concepts = {(c["subject"], c["concept"]) for c in gaps}
            gap_pool = [q for q in subj_pool if (q["subject"], q["concept"]) in gap_concepts]
            avg_gap_m = sum(c["mastery"] for c in gaps) / len(gaps)
            pref = (
                difficulty
                if difficulty != "Adaptive"
                else _preferred_difficulties_for_concept("Adaptive", avg_gap_m)[0]
            )
            pick_from_pool(gap_pool, gap_quota, pref)
            targeted_labels.extend(
                f"{c['concept']} ({c['mastery']}%)" for c in gaps[:3]
            )

        if needs and len(selected) < num_questions:
            np_concepts = {(c["subject"], c["concept"]) for c in needs}
            np_pool = [q for q in subj_pool if (q["subject"], q["concept"]) in np_concepts]
            pref = "Medium" if difficulty == "Adaptive" else difficulty
            pick_from_pool(np_pool, min(np_quota, num_questions - len(selected)), pref)
            targeted_labels.extend(
                f"{c['concept']} ({c['mastery']}%)" for c in needs[:2]
            )

        if strong and strong_quota > 0 and len(selected) < num_questions:
            st_concepts = {(c["subject"], c["concept"]) for c in strong}
            st_pool = [q for q in subj_pool if (q["subject"], q["concept"]) in st_concepts]
            pref = "Hard" if difficulty == "Adaptive" else difficulty
            pick_from_pool(st_pool, min(strong_quota, num_questions - len(selected)), pref)

        note = "Weighted 70% Knowledge Gaps, 20% Needs Practice, and 10% Strong revision based on your history."
    else:
        # Mixed Practice or Recommended fallback when insufficient history exists
        by_concept = {}
        shuffled_pool = list(subj_pool)
        random.shuffle(shuffled_pool)
        for q in shuffled_pool:
            by_concept.setdefault((q["subject"], q["concept"]), []).append(q)

        # Pick 1 question per distinct concept first for broad coverage
        concept_keys = list(by_concept.keys())
        random.shuffle(concept_keys)
        diff_pref = difficulty if difficulty != "Adaptive" else "Medium"
        for c_key in concept_keys:
            if len(selected) >= num_questions:
                break
            pick_from_pool(by_concept[c_key], 1, diff_pref)

        if mode == "Recommended for Me":
            note = f"No prior weak concepts recorded in **{subject}** yet — generated a balanced subject assessment."
        else:
            note = f"Mixed practice sampled across concepts in **{subject}**."

    # Top up remaining slots without duplicates
    if len(selected) < num_questions:
        pick_from_pool(subj_pool, num_questions - len(selected), difficulty)

    random.shuffle(selected)
    return {
        "questions": selected[:num_questions],
        "targeted_concepts": targeted_labels,
        "note": note,
    }


def generate_practice(responses, gap_report, subject_filter=None, num_questions=5):
    """Backward-compatible wrapper returning a list of recommended practice questions."""
    pack = generate_practice_test(
        QUESTION_BANK,
        responses,
        subject=subject_filter or "All Subjects",
        mode="Recommended for Me",
        difficulty="Adaptive",
        num_questions=num_questions,
    )
    return pack["questions"]


def generate_practice_insight(results):
    """Generate a dynamic AI Practice Insight from the submitted practice test outcomes."""
    if not results:
        return "Complete a practice test to receive targeted feedback."

    concept_stats = {}
    for r in results:
        c = r["concept"]
        concept_stats.setdefault(c, {"correct": 0, "total": 0})
        concept_stats[c]["total"] += 1
        if r["is_correct"]:
            concept_stats[c]["correct"] += 1

    strong_in_test = [
        c for c, s in concept_stats.items() if s["correct"] == s["total"]
    ]
    missed_in_test = [
        (c, s["correct"], s["total"])
        for c, s in concept_stats.items()
        if s["correct"] < s["total"]
    ]
    missed_in_test.sort(key=lambda item: item[1] / item[2])

    if not missed_in_test:
        topics = ", ".join(strong_in_test[:3])
        return (
            f"Excellent session! You answered every question correctly across **{topics}**. "
            "Try increasing difficulty to **Hard** or assessing a new Computer Science subject."
        )

    weak_c, w_corr, w_tot = missed_in_test[0]
    tip = CONCEPT_KNOWLEDGE.get(weak_c, {}).get(
        "tip", f"Review the core rules of {weak_c}."
    )
    if strong_in_test:
        strong_str = ", ".join(strong_in_test[:2])
        return (
            f"You handled **{strong_str}** well, but **{weak_c}** caused difficulty ({w_corr}/{w_tot} correct). "
            f"{tip}"
        )
    return (
        f"**{weak_c}** needs focused review ({w_corr}/{w_tot} correct in this test). "
        f"{tip}"
    )


def generate_learning_plan(gap_report_or_results, responses=None):
    """
    Generate 'YOUR PERSONALIZED LEARNING ROADMAP' from the student's actual
    2-3 weakest assessed concepts (ignoring 'Not Assessed' concepts).
    """
    if isinstance(gap_report_or_results, list):
        responses = gap_report_or_results
        gap_report = detect_knowledge_gaps(responses)
    else:
        gap_report = gap_report_or_results

    assessed = gap_report["assessed"]
    if not assessed:
        return {
            "has_data": False,
            "steps": [],
            "estimated_time": "0 minutes",
            "priority_concepts": [],
            "recommended_next_assessment": "Take your first Adaptive Assessment in Python Programming, DSA, or DBMS.",
            "overall_recommendation": "Complete an assessment first so I can build your personalized learning plan.",
            "markdown": "Complete an assessment first so I can build your personalized learning plan.",
        }

    weak_targets = [c for c in assessed if c["mastery"] < 75]
    targets = weak_targets[:3] if weak_targets else assessed[:3]

    steps = []
    total_minutes = 0
    for idx, item in enumerate(targets, start=1):
        concept = item["concept"]
        subject = item["subject"]
        mastery = item["mastery"]
        info = CONCEPT_KNOWLEDGE.get(concept, {})
        study_items = info.get(
            "study",
            [f"Review core concepts of {concept}", f"Trace {concept} examples"],
        )

        mins = 25 if mastery < 50 else (20 if mastery < 75 else 10)
        total_minutes += mins
        target_pct = 75 if mastery < 75 else 90

        steps.append(
            {
                "priority_num": idx,
                "priority": f"Priority {idx}",
                "subject": subject,
                "concept": concept,
                "mastery": mastery,
                "status": item["status"],
                "why_selected": item["reason"],
                "what_to_study": study_items,
                "recommended_activity": f"Open AI Tutor for {subject} → {concept} and review Common Mistakes.",
                "practice_target": f"Complete 5 targeted {concept} questions and reach {target_pct}%+ mastery.",
                "minutes": mins,
            }
        )

    priority_labels = [f"{s['subject']} → {s['concept']} ({s['mastery']}%)" for s in steps]
    top_step = steps[0]
    next_assessment = (
        f"Run a 5-question **Recommended for Me** practice test on **{top_step['subject']}**, "
        f"then retake an Adaptive Assessment in **{top_step['subject']}**."
    )
    if weak_targets:
        overall_rec = (
            f"Focus first on **{top_step['subject']} → {top_step['concept']}** ({top_step['mastery']}%), "
            f"then work through Priority 2–{len(steps)} before taking your next full assessment."
        )
    else:
        overall_rec = (
            "All assessed concepts are currently Strong (≥75%). Use this plan for periodic Hard-difficulty "
            "revision and explore unassessed Computer Science subjects."
        )

    lines = ["## YOUR PERSONALIZED LEARNING ROADMAP\n"]
    for s in steps:
        lines.append(f"### {s['priority']}")
        lines.append(f"- **Subject:** {s['subject']}")
        lines.append(f"- **Concept:** {s['concept']}")
        lines.append(f"- **Current Mastery:** {s['mastery']}% ({s['status']})")
        lines.append(f"- **Why this was selected:** {s['why_selected']}")
        lines.append(f"- **What to study:** {'; '.join(s['what_to_study'])}")
        lines.append(f"- **Recommended activity:** {s['recommended_activity']}")
        lines.append(f"- **Practice target:** {s['practice_target']}\n")

    lines.append(f"**Estimated study time:** ~{total_minutes} minutes")
    lines.append(f"**Recommended next assessment:** {next_assessment}")
    lines.append(f"**Overall recommendation:** {overall_rec}")

    return {
        "has_data": True,
        "steps": steps,
        "estimated_time": f"~{total_minutes} minutes",
        "priority_concepts": priority_labels,
        "recommended_next_assessment": next_assessment,
        "overall_recommendation": overall_rec,
        "markdown": "\n".join(lines),
    }


def pick_adaptive_question(subject, target_difficulty, asked_questions):
    """
    Select the next question for an adaptive assessment:
      1. Match subject (or any subject if 'All Subjects') + target_difficulty
      2. Prefer concepts not yet asked in this assessment
      3. Fall back gracefully to nearest difficulty if exact pool is exhausted
    """
    asked_texts = {q["question"] for q in asked_questions}
    asked_concepts = {q["concept"] for q in asked_questions}

    pool = [
        q
        for q in QUESTION_BANK
        if (subject == "All Subjects" or q["subject"] == subject)
        and q["question"] not in asked_texts
    ]
    if not pool:
        return None

    # Order fallback difficulties cleanly around target_difficulty
    if target_difficulty == "Hard":
        diff_order = ["Hard", "Medium", "Easy"]
    elif target_difficulty == "Easy":
        diff_order = ["Easy", "Medium", "Hard"]
    else:
        diff_order = ["Medium", "Easy", "Hard"]

    for diff in diff_order:
        diff_pool = [q for q in pool if q["difficulty"] == diff]
        if diff_pool:
            fresh_concept = [q for q in diff_pool if q["concept"] not in asked_concepts]
            return random.choice(fresh_concept if fresh_concept else diff_pool)

    return random.choice(pool)
