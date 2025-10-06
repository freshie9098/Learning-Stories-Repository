class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # 5 -> no change; 10-> 5 change 1 required ; 20 --> 10 change and 5 change
        # or 5*3 changes.
        five = ten = twenty = 0
        for bill in bills:
            if bill==5:
                five+=1
            elif bill==10:
                ten+=1
                if five:
                    five-=1
                else:
                    return False
            else:
                twenty+=1
                if ten and five:
                    ten-=1
                    five-=1
                elif five>=3:
                    five-=3
                else:
                    return False
        return True
