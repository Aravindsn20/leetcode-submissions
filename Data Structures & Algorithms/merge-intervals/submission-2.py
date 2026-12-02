class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        #sort the intervlas in increasig order of te start Time!
        intervals.sort(key = lambda i : i[0])

        res = []

        res.append(intervals[0]) # appending the 1st value
        lastElement = res[-1][1]
        
        for start, end in intervals[1:]:
            lastElement = res[-1][1]

            if lastElement >= start:
                lastElement = max(lastElement, end) 
                res[-1][1] = lastElement
            else:
                res.append([start, end])

        return res