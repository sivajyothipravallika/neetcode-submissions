class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_map = {}
        t_map = {}

        for character in s:
            s_map[character] = s_map.get(character, 0) + 1

        for character in t:
            t_map[character] = t_map.get(character, 0) + 1

        return s_map == t_map