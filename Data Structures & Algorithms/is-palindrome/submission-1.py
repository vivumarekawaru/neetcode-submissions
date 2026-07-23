class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_p=[]
        for x in s.lower():
            if  96<ord(x)<123 or 47<ord(x)<58:
                s_p.append(x)
        s_c=s_p.copy()
        (s_c.reverse())
        s_r="".join(s_c)
        s_s="".join(s_p)
        return (s_r==s_s)

            