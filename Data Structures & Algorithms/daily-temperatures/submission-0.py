class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        res = [0] * len(temperatures)
        prev = 0
        for i in range(0,len(temperatures)):
            while s and temperatures[i] > temperatures[s[-1]]:
                prev = s[-1]
                s.pop()
                res[prev] = i-prev
            s.append(i)
        return res
