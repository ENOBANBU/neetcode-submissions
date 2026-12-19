class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #create hashmap to keep track of #s and their frequencies
        count = {}
        #create bucket for bucket sort
        bucket = [[] for i in range(len(nums) + 1)]

        #count frequencies
        for n in nums:
            count[n] = 1 + count.get(n, 0)
        #sort #s in bucket by frequencies
        for n, c in count.items():
            bucket[c].append(n) #going through and appending each n that fits into that bucket
        
        ans = []

        #going through bucket backwards
        for i in range(len(bucket) - 1, 0, -1):
            #nested loop to iterate through each bucket
            for n in bucket[i]:
                ans.append(n)
                if len(ans) == k:
                    return ans
        