class Solution:
    def isPalindrome(self, s: str) -> bool:
        p_s=0
        p_e=len(s)-1

        while (p_s<p_e):
            if not s[p_s].isalnum():
                p_s+=1
                continue
            if not s[p_e].isalnum():
                p_e-=1
                continue
            if s[p_e].lower()!=s[p_s].lower():
                return(False)
            p_s+=1
            p_e-=1
        return (True)

            