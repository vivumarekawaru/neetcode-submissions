class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        p_s=0
        p_e=len(s)-1

        while (p_s<p_e):
            v_s=ord(s[p_s])
            v_e=ord(s[p_e])
            if not (96<v_s<123 or 47<v_s<58):
                p_s+=1
                continue
            if not (96<v_e<123 or 47<v_e<58):
                p_e-=1
                continue
            if v_s!=v_e:
                return(False)
            p_s+=1
            p_e-=1
        return (True)

            