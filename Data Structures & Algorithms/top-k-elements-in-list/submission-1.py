class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=[[] for _ in range(len(nums)+1)]
        dic={}
        out=[]
        for n in nums:
            if n in dic:
                dic[n]+=1
            else:
                dic[n]=1

        for _ in dic:
            freq[dic[_]].append(_)

        for _ in range(len(freq)-1,0,-1):
            for z in freq[_]:
                out.append(z)
                if len(out)==k:
                    break
            else:
                continue
            break

        return(out)

        
           