from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        degree = defaultdict(int)  # out - in

        for a, b in pairs:
            graph[a].append(b)
            degree[a] += 1
            degree[b] -= 1

        # start node: jiska out - in == 1 ho, nahi mila to koi bhi node
        start = pairs[0][0]
        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # Hierholzer's algorithm (iterative)
        path = []
        stack = [start]
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]