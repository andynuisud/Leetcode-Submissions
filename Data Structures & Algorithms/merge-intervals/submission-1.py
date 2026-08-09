class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        '''
            First sort the arrays, and we then check if the middle values ( ight >= left ) <- merge these two 
        '''

        intervals = sorted(intervals, key=lambda x:x[0])

        if not intervals:
            return []
            
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            left, right = intervals[i][0], intervals[i][1]

            if left <= res[-1][1]:
                res[-1][1] = max(res[-1][1], right)
            else: 
                res.append([left, right])

        return res