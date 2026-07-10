class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic={}
        for x in strs:
            obj=[y for y in x]
            obj.sort()
            obj="".join(obj)
            if obj not in dic:
                dic[obj]=[x]
            else:
                dic[obj].append(x)
        return [x for x in dic.values()]