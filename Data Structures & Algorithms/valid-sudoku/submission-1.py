class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ver=[set({}) for _ in range (9)]
        hor=[set({}) for _ in range (9)]
        box=[set({}) for _ in range (9)]

        box_x=-1

        for x in range(9):
            box_y=-3

            if x%3==0:
                box_x+=1

            for y in range(9):

                if y%3==0:
                    box_y+=3

                val=board[x][y]

                if val==".":
                    continue

                if val in hor[x]:
                    return (False)
                else: 
                    hor[x].add(val)

                if val in ver[y]:
                    return (False)
                else:
                    ver[y].add(val)

                if val in box[box_x+box_y]:
                    return (False)
                else:
                    box[box_x+box_y].add(val)
        return(True)