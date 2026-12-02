class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1
        heap=[]
        for c in counts:
            freq = counts[c]
            heapq.heappush(heap, (freq, c))
            if len(heap) > k:
                heapq.heappop(heap)
            
        arr=[]

        for i in range(0, k):
            arr.append(heapq.heappop(heap)[1])
        return arr


    # redone on 12-2-26, implemented basic solution intuitively 
    def topKFrequent0(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1
        arr = []
        for c in counts:
            t = (counts[c], c)
            arr.append(t)
        arr.sort(key=lambda x:x[0], reverse=True)
        out=[]
        for i in range(k):
            out.append(arr[i][1])
        return out 
























    # original:  commented 12-2-26
    # def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #     dd=defaultdict(int)
                
    #     for i,n in enumerate(nums):            
    #         dd[n] += 1
        
    #     pq=[]
    #     for n in dd:
    #         # make negative to store as maxheap
    #         freq=dd[n]
    #         heapq.heappush(pq,(-freq,n))

    #     res=[]
    #     for i in range(k):
    #         (freq,n)=heapq.heappop(pq)
    #         res.append(n)

    #     return res