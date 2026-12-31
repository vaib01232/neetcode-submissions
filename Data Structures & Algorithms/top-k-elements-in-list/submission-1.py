class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # freq = [0 for num in range(len(nums))]
        # for num in nums:
        #     freq[num] += 1
        # count = 1
        # res = []
        # print(freq)
        # for num in range(len(freq) - 1, 0, -1):
        #     if freq[num] == 0:
        #         continue
        #     if count <= k:
        #         res.append(freq[num])
        #         count += 1
        #     print(freq[num])

        # return res
        
        freq = {}
        n = len(nums)
        for i in nums:
            freq[i] = freq.get(i,0) + 1
        freqList = [[] for _ in range(n+1)]
        for i in freq:
            freqList[freq[i]].append(i)
        res = []
        for i in range(n,0,-1):
            for j in freqList[i]:
                res.append(j)
                if len(res)==k:
                    return res
        
        