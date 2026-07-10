class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic_s={}
        dic_t={}
        if len(s)!=len(t):
            return (False)
        for n in range(len(s)):
            if s[n] in dic_s:
                dic_s[s[n]]+=1
            else:
                dic_s[s[n]]=1
            if t[n] in dic_t:
                dic_t[t[n]]+=1
            else:
                dic_t[t[n]]=1
        return(dic_s==dic_t)