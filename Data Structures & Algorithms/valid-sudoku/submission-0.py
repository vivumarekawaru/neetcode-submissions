class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        dic={str(_):[1] for _ in range(10)}
        box_pointer=[1,4,7]
        for_n=[-1,0,1]

        try:
            #hor_check:
            for x in board:
                psudo_dic=dic.copy()
                for y in x:
                    if y==".":
                        continue
                    psudo_dic.pop(y)

            #ver_check:
            for y in range(9):
                psudo_dic=dic.copy()
                for x in board:
                    if x[y]==".":
                        continue
                    psudo_dic.pop(x[y])

            #box check:
            for x in box_pointer:
                for y in box_pointer:
                    psudo_dic=dic.copy()
                    for nx in for_n:
                        for ny in for_n:
                            var=board[(nx+x)][ny+y]
                            if var==".":
                                continue
                            psudo_dic.pop(var)

        except:
            return(False)
        return(True)