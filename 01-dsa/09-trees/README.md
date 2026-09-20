# Tree Questions

Completed problems:

1. [01-Invert Binary Tree.py](01-Invert%20Binary%20Tree.py) — invert a binary tree using recursion
2. [02-Maximum Depth of Binary Tree.py](02-Maximum%20Depth%20of%20Binary%20Tree.py) — DFS depth calculation
3. [03-Diameter of Binary Tree.py](03-Diameter%20of%20Binary%20Tree.py) — longest path through any node
4. [04-Balanced Binary Tree.py](04-Balanced%20Binary%20Tree.py) — subtree height check with balance validation
5. [05-Same Tree.py](05-Same%20Tree.py) — structure and value comparison
6. [06-Subtree of Another Tree.py](06-Subtree%20of%20Another%20Tree.py) — subtree matching via recursive comparison
7. [07-Lowest Common Ancestor of a BST.py](07-Lowest%20Common%20Ancestor%20of%20a%20BST.py) — BST ancestor lookup
8. [08-Binary Tree Level Order Traversal.py](08-Binary%20Tree%20Level%20Order%20Traversal.py) — BFS level-by-level traversal
9. [09-Binary Tree Right Side View.py](09-Binary%20Tree%20Right%20Side%20View.py) — rightmost node per level
10. [10-Count Good Nodes in Binary Tree.py](10-Count%20Good%20Nodes%20in%20Binary%20Tree.py) — track max-so-far on root-to-node path
11. [11-Validate Binary Search Tree.py](11-Validate%20Binary%20Search%20Tree.py) — range-based BST validation
12. [12-Kth Smallest Element in a BST.py](12-Kth%20Smallest%20Element%20in%20a%20BST.py) — inorder traversal for sorted order
13. [13-Construct Binary Tree from Preorder and Inorder Traversal.py](13-Construct%20Binary%20Tree%20from%20Preorder%20and%20Inorder%20Traversal.py) — reconstruct tree from traversal data
14. [14-Binary Tree Maximum Path Sum.py](14-Binary%20Tree%20Maximum%20Path%20Sum.py) — best path sum through any node
15. [15-Serialize and Deserialize Binary Tree.py](15-Serialize%20and%20Deserialize%20Binary%20Tree.py) — preorder serialization using null markers

Review plan:
- Daily: revise 2 problems
- Weekly: revisit the hardest 3 problems
- Keep one file per problem with the question, intuition, and final code

## Tree Revision Cheat Sheet

### 1) Core patterns to memorize
- DFS recursion = most tree problems
- BFS / queue = level-order questions
- Inorder traversal on BST = sorted order
- Path-state recursion = keep best answer + local result
- Range bounds = BST validation
- Null markers = tree serialization

### 2) Problem-by-problem memory cues
- 01. Invert Binary Tree: swap left/right recursively; same logic as mirror image
- 02. Maximum Depth of Binary Tree: return 1 + max(left, right)
- 03. Diameter of Binary Tree: longest path can pass through any node; track best + subtree height
- 04. Balanced Binary Tree: return -1 if subtree is unbalanced; otherwise height is valid
- 05. Same Tree: both trees must match in value and structure
- 06. Subtree of Another Tree: check isSameTree for every node in the main tree
- 07. Lowest Common Ancestor of a BST: if root value is between p and q, root is LCA
- 08. Binary Tree Level Order Traversal: use queue and process nodes per level size
- 09. Binary Tree Right Side View: keep the last node seen at each level
- 10. Count Good Nodes in Binary Tree: maintain max_so_far while descending
- 11. Validate Binary Search Tree: recurse with low/high boundaries; node must stay within range
- 12. Kth Smallest Element in a BST: inorder gives ascending order; stop when count reaches k
- 13. Construct Binary Tree from Preorder and Inorder: map inorder value to index; use preorder to choose root
- 14. Binary Tree Maximum Path Sum: downward path returns best contribution, global answer stores max path
- 15. Serialize and Deserialize Binary Tree: use null markers like # to represent missing nodes

### 3) Quick interview checklist
- Is this a tree traversal problem? -> DFS or BFS
- Is it a BST? -> use BST properties or inorder traversal
- Does the answer depend on path? -> track max path / max-so-far
- Does the structure need reconstruction? -> use preorder/inorder or hash maps
- Is the tree being encoded/decoded? -> use null markers

### 4) Most important concepts to revise weekly
- recursion with return values
- postorder for subtree problems
- level-order BFS with queue
- range-based BST checks
- global-vs-local state in path problems

### 5) One-line recall mantra
When the problem is about tree structure, think in terms of recursion, boundaries, and path state; when it is about BST, think sorted order and valid ranges.
