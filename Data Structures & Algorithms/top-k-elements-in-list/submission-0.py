class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        out=[[] for _ in range(k)]
        output=[]

        for n in nums:
            if n in dic:
                dic[n]+=1
            else:
                dic[n]=1

        out=(sorted(dic.items(),key=lambda it: it[1],reverse=True))
        for _ in range(k):
            output.append(out[_][0])
        return (output)
           