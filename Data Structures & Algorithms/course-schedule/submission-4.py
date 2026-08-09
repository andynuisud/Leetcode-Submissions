class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
            We are given array prerequisites -> prerequisites[i] = [a,b]
            We want to make sure that we take course b before we take course a 
            We are also given numCourses, where we need to complete the total number of courses
            Return true if we can finish all the courses and false if its impossible

            Case 1: 
            numCourses = 2, prereqs = [[0, 1]]
            Course 1 doesn't have a prereq, so we can take 0 

            Case 2: 
            numCourses = 2, prereqs = [[0, 1], [1, 0]]
            Course 1 has a prereq of 0, Course 0 has a prereq of 1
            So that means that this is impossible

            0 -> 1 -> 0 (This creates a cycle)
            Detect the cycle first; 0 -> 1 -> 0 

            visited = set()
            visited.add(node)
            #TODO do operation
            visited.remove(node)
        
            If we find a course that is already in the DFS path, that means that theres a cycle
            We can return False

            As we explore the courses, we want to memoize so we dont compute it again 
        """

        prereqMap = [[] for _ in range(numCourses)]

        for course, prereq in prerequisites: 
            prereqMap[course].append(prereq)

        visited = set()

        def dfs(node):
            if node in visited: 
                return False 

            if prereqMap[node] == []:
                return True 

            visited.add(node)

            for prereq in prereqMap[node]:
                if not dfs(prereq):
                    return False
            
            visited.remove(node)
            prereqMap[node] = []
            
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False 

        return True 