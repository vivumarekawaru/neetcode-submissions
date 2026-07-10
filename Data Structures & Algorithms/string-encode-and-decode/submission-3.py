class Solution:

    def encode(self, strs: List[str]) -> str:
        length=[len(n) for n in strs]
        s=" ".join(strs)
        str_len=str(sum(length)+len(length)-1)
        meta_data=" ".join(map(str,length))
        s=(str_len+"--"+s+"--"+meta_data)
        return(s)

    def decode(self, s: str) -> List[str]:
        ind=s.find("--")
        str_len=int(s[:ind])
        if str_len==-1:
            return([])
        out=[]
        pointer=ind+2
        for _ in map(int,s[ind+4+str_len:].split()):
            out.append(s[pointer:pointer+_])
            pointer+=_+1
        return(out)