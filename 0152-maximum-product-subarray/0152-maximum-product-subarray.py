
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        left = 1
        right = 1
        ans = nums[0]

        for i in range(n):
            left *= nums[i]
            right *= nums[n-i-1]

            ans = max(ans, left, right)

            if left == 0:
                left = 1

            if right == 0:
                right = 1

        return ans
