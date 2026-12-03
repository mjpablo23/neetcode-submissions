class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i,j=0,len(numbers)-1
        while i < j:
            if (numbers[i] + numbers[j]) == target:
                return [i+1, j+1]
            elif (numbers[i] + numbers[j]) > target:
                j -= 1
            elif (numbers[i] + numbers[j]) < target:
                i += 1
        return []



























    # def twoSum(self, numbers: List[int], target: int) -> List[int]:
    #     i,j=0,len(numbers)-1
    #     while i<j:
    #         ni,nj=numbers[i],numbers[j]
    #         print(f"i,j:{i},{j}, ni,nj: {ni},{nj}")
    #         if ni+nj==target:
    #             return [1+i,1+j]
    #         if ni+nj>target:
    #             j -= 1
    #         if ni+nj<target:
    #             i+=1
    #     return []