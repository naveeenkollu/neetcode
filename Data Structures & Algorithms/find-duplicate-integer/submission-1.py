class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums.sort()

        l,r = 0,1

        while l < len(nums):
            if nums[l] == nums[r]:
                return nums[l]
            l += 1
            r += 1

