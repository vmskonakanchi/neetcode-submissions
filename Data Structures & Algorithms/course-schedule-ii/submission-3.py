class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)

        for idx,pre in enumerate(prerequisites):
            graph[pre[0]].append(pre[1])

        visiting = set()
        visited = set()
        result = []

        def has_cycle(node):
            if node in visited:
                return False
            if node in visiting:
                return True
            visiting.add(node)
            for n in graph[node]:
                if has_cycle(n):
                    return True
            visiting.remove(node)
            visited.add(node)
            result.append(node)
            return False

        for course in range(numCourses):
            if has_cycle(course):
                return []

        return result
            
            