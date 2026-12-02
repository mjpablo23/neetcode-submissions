class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mp={}
        for n in nums:
            if n in mp:
                return True 
            else:
                mp[n]=1
        return False

    # saved, working, commented 12-2-26
    # def hasDuplicate(self, nums: List[int]) -> bool:
    #     dd={}
    #     for n in nums:
    #         if n in dd:
    #             return True
    #         else:
    #             dd[n] = 1
    #     return False
