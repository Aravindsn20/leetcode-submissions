class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # # Hashamp to count the freq
        # hashmap = {}
        # for n in nums:
        #     hashmap[n] = hashmap.get(n , 0) + 1
        # # sort it in desc of freq
        # res = []
        # sorted_s = sorted(hashmap.items(), key = lambda i: i[1], reverse = True)
        # # return k items
        # return [i[0] for i in sorted_s[:k]]
        hashmap = {}
        res = []
        for n in nums:
            hashmap[n] = hashmap.get(n , 0) + 1
        
        freq = [[] for _ in range(len(nums) + 1)]

        for n, c in hashmap.items():
            freq[c].append(n)
        
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

        