class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #hashmap to store value and frequencies
        hashfreq = {}
        #bucket sort alg that sort values by their frequencies, a bucket for max frequency
        bucket = [[] for i in range(len(nums) + 1)]

        for i in nums:
            hashfreq[i] = 1 + hashfreq.get(i, 0)

        for n, c in hashfreq.items():
            bucket[c].append(n)
        
        ans = []

        for key in range(len(bucket) - 1, 0, -1):
            for val in bucket[key]:
                ans.append(val)
                if len(ans) == k:
                    return ans



        