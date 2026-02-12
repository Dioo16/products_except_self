from typing import List
import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products_except_self = []

        for number in nums:
            nums_except_self = list(nums)
            nums_except_self.remove(number)
            products_except_self.append(math.prod(nums_except_self))

        return products_except_self




test = Solution()

test.productExceptSelf([1,2,4,6])