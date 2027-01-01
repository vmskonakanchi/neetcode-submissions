class Solution:

    def encode(self, strs: List[str]) -> str:
        final = []

        for s in strs:
            final.append(str(len(s)))
            final.append("#")
            final.append(s)

        return "".join(final)


    def decode(self, s: str) -> List[str]:
        cur = 0
        final = []
        # 5Hello5World
        # 12HelloVamsiKo5World
        while cur < len(s):
            j = cur
            while s[j] != '#':
                j += 1
            str_length = int(s[cur:j])
            start = j + 1
            word = s[start: start + str_length]
            final.append(word)
            cur = start + str_length
        
        return final
