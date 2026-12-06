class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        
        # print(f"mid: {mid}")
        while l <= r:
            mid = (l+r)/2
            if (l+r) % 2 == 1:
                mid = (l+r-1)/2
            mid = int(mid)
            # print(f"nums[mid] > target: {nums[mid]} > {target}, r = mid: r = {mid}")
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:                
                # search left 
                r = mid - 1
                print(f"nums[mid] > target: {nums[mid]} > {target}, r = mid: r = {mid}")
            else:
                # search right
                l = mid + 1
                print(f"nums[mid] < target: {nums[mid]} < {target}, l = mid: l = {mid}")
        return -1
