class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        trips = set()
        nums.sort()
        for i in range(len(nums)):
            j = i + 1
            k = len(nums)- 1
            while j < k :
                num_sum = nums[i] + nums[j] + nums[k]
                if num_sum == 0:
                    trips.add(tuple([nums[i], nums[j], nums[k]]))
                    j += 1
                    k -= 1
                elif num_sum < 0:
                    j += 1
                else:
                    k -= 1
        return [list(t) for t in trips]
        


