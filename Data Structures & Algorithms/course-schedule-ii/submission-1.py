class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # creaste an adj list to track the number courses for a pre-req
        adj = {i : [] for i in range(numCourses)}
        indegree = [0] * numCourses # number of pre-req to be completed by a course
        res = [] # to capture the order of teh pre-req

        # Scan the input - pre-req lsit, and then fill in oth the adj, and indegree
        for crs, pre in prerequisites:
            adj[pre].append(crs)
            indegree[crs] += 1

        # Take the BFS Approach
        queue = deque()

        # run through the indegree and if its emptty list, add to teh queu for processing
        for i in range(len(indegree)):
            if indegree[i] == 0:
                queue.append(i)
        
        while queue:
            node = queue.pop()
            res.append(node)

            for n in adj[node]:
                indegree[n] -= 1 # removing the course pre-req form the list
                if indegree[n] == 0:
                    queue.append(n)
        
        return res if numCourses == len(res) else []