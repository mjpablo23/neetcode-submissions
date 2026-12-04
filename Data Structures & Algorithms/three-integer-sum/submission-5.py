class Solution:
        def threeSum(self, nums: List[int]) -> List[List[int]]:
            nums.sort()
            res = []
            for i,a in enumerate(nums):
                if i > 0 and nums[i-1] == a:
                    continue
                l,r = i+1, len(nums)-1
                if l >= r:
                    continue 
                
                while l < r:
                    threeSum = a + nums[l] + nums[r]
                    if threeSum < 0:
                        # sum too small, increase
                        l += 1
                    elif threeSum > 0:
                        # sum too big, decrease
                        r -= 1
                    else:
                        # match
                        r1 = [a,nums[l],nums[r]]
                        res.append(r1)
                        l += 1
                        while l < r and nums[l] == nums[l-1]:
                            l += 1
            return res 


















    # def threeSum(self, nums: List[int]) -> List[List[int]]:
    #     nums.sort()
    #     res = []
    #     for i,a in enumerate(nums):
    #         if i > 0 and nums[i-1] == a:
    #             continue
    #         j,k = i+1, len(nums)-1
    #         print(f"start while loop, nums: {nums}")
    #         while j < k:
    #             if nums[j] + nums[k] < nums[i]:
    #                 print(f"nums[j] + nums[k] < nums[i]: {nums[j]} + {nums[k]} < {nums[i]}, sum too small, increment j")
    #                 j += 1
    #             elif nums[j] + nums[k] > nums[i]:
    #                 print(f"nums[j] + nums[k] > nums[i]: {nums[j]} + {nums[k]} > {nums[i]}, sum too big, decrement k")
    #                 k -= 1                    
    #             elif nums[j] + nums[k] == nums[i]:
    #                 print(f"nums[j] + nums[k] == nums[i]: {nums[j]} + {nums[k]} == {nums[i]}")
    #                 r1 = [nums[i], nums[j], nums[k]]
    #                 res.append(r1)
    #                 print(f"append to result r1 {r1}: res: {res}")
    #                 while nums[j] == nums[j-1] and j < k:
    #                     j += 1
    #     return res 



























    # def threeSum(self, nums: List[int]) -> List[List[int]]:
    #     nums.sort()
    #     print(f"nums: {nums}")
    #     resultList = []
    #     for i in range(len(nums)):
    #         res = []
    #         a = nums[i]
    #         if i>0 and a == nums[i-1]:
    #             continue
    #         l, r = i+1, len(nums)-1
    #         # find l,r such that nums[l] + nums[r] = -a
    #         while l < r:
    #             b = nums[l]
    #             c = nums[r]
    #             total = a+b+c
                
    #             if total == 0:
    #                 res = [a,b,c]
    #                 resultList.append(res)
    #                 while nums[l] == b and l < r:
    #                     l += 1
    #                 while nums[r] == c and l < r:
    #                     r -= 1 
    #             #     l += 1
    #             # if b == nums[l-1] and l-1 > i:
    #             #     l += 1
    #             #     continue
    #             # if r+1 < len(nums)-1 and c == nums[r+1]:
    #             #     r -= 1
    #             #     continue 
                
                
    #             if (total > 0):
    #             # if (b+c > 0):
    #                 # too big, shift right pointer to the left
    #                 r = r-1
    #             if (total < 0):
    #             # if (b+c < 0):
    #                 # too small, shift left pointer to the right
    #                 l = l + 1

    #             # if b+c == -a:
    #             #     res = [a,b,c]
    #             #     resultList.append(res)
    #             #     l += 1

    #     return resultList