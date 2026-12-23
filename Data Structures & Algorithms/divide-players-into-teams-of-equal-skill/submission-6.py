class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        
        tgt = sum(skill) // (len(skill) // 2)
        dct = {}
        chem = 0
        for i in range(len(skill)):
            
            if tgt - skill[i] in dct:
                chem += (tgt - skill[i]) * skill[i]
                dct[tgt - skill[i]] -= 1
                if dct[tgt - skill[i]] <= 0:
                    del dct[tgt - skill[i]]
            else:
                dct[skill[i]] = dct.get(skill[i], 0) + 1
        if not dct:
            return chem
        return -1



        
            
