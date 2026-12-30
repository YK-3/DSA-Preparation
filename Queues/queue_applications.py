
"""
Concept: Queue Applications

Applications:
1. Breadth-First Search (BFS)
2. Task Scheduling using FIFO

BFS:
Visits graph nodes level by level.

Task Scheduling:
Processes tasks in arrival order.

Time Complexity:
BFS: O(V + E)
Task Scheduling: O(n)

Space Complexity:
BFS: O(V)
Task Scheduling: O(n)
"""

from collections import deque


# Application 1: Breadth-First Search
def bfs(graph, start):
    visited = set()
    queue = deque([start])

    visited.add(start)

    print("BFS Traversal:", end=" ")

    while queue:
        current = queue.popleft()

        print(current, end=" ")

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    print()


# Application 2: Task Scheduling
def task_scheduling(tasks):
    queue = deque(tasks)

    print("\nTask Scheduling:")

    while queue:
        task = queue.popleft()
        print(f"Processing: {task}")


# Main program
if __name__ == "__main__":

    # Graph represented using adjacency list
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": [],
        "F": []
    }

    # Perform BFS
    bfs(graph, "A")

    # Schedule tasks in FIFO order
    tasks = [
        "Task 1",
        "Task 2",
        "Task 3",
        "Task 4"
    ]

    task_scheduling(tasks)
