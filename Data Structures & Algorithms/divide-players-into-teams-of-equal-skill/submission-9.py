class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        
        tgt = sum(skill) // (len(skill) // 2)
        dct = {}
        chem = 0
        for i in range(len(skill)):
            c = tgt - skill[i]
            if c in dct:
                chem += c * skill[i]
                dct[c] -= 1
                if dct[c] <= 0:
                    del dct[c]
            else:
                dct[skill[i]] = dct.get(skill[i], 0) + 1
        if not dct:
            return chem
        return -1



        
            
