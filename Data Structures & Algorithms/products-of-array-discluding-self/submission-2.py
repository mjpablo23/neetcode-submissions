class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        prefix=[1]*n # prefix
        suffix=[1]*n # suffix
        prod1 = 1
        prod2 = 1

        for i in range(1, len(nums)):
            # prod1 *= nums[i-1]
            prefix[i] = nums[i-1] * prefix[i-1]
            # print(f'i: {i}, prefix[i]: {prefix[i]}')
        for i in range(n-2, -1, -1):
            prod2 *= nums[i]
            suffix[i] = nums[i+1] * suffix[i+1]
            # print(f'i: {i}, suffix[i]: {suffix[i]}')

        arr = []
        for i in range(n):
            arr.append(prefix[i]*suffix[i])

        return arr