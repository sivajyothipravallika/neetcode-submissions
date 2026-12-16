class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            counts = {}
            for char in word:
                counts[char] = counts.get(char, 0) + 1

            key = frozenset(counts.items())
            groups.setdefault(key, []).append(word)

        return list(groups.values())