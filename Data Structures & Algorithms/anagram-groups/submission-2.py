class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lenow = len(strs)
        
        if lenow == 0:
            return [strs]
        if lenow == 1:
            return [strs]
        
        groups = {}
        visited = set()
        
        for i in range(lenow):
            for j in range(lenow):  
                if sorted(strs[i]) == sorted(strs[j]):
                    key = tuple(sorted(strs[i]))
                    if key not in groups:
                        groups[key] = []
                    if j not in visited: 
                        groups[key].append(strs[j])
                        visited.add(j)
        
        return list(groups.values())  