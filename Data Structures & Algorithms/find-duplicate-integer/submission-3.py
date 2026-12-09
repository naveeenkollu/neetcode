class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums.sort()

        # Detect if the cycle exists

        slow = 0
        fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break


        while fast != slow:
            slow = nums[slow]
            fast = nums[fast]

        return slow

