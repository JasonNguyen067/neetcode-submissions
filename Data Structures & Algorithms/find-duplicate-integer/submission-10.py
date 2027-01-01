class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow2 = 0

        while slow2 != slow:
            slow = nums[slow]
            slow2 = nums[slow2]

            if slow == slow2:
                return slow

        # Time complexity is O(N)
        # Space complexity is O(1)

        #Since the fast pointer travels twice as far as the slow pointer, when they meet, the distance traveled by the slow pointer must be a multiple of the cycle length. Resetting one pointer and moving both at equal speeds guarantees they meet at the cycle entrance.