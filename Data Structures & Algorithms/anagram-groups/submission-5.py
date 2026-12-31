class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = defaultdict(list)

        for s in strs:
            # we need to calculate the key for every string
            s_key = [0] * 26

            for c in s:
                s_key[ord(c) - ord('a')] += 1
            
            anagram_dict[tuple(s_key)].append(s)
        
        return list(anagram_dict.values())