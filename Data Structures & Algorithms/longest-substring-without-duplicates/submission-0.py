class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        state = set()
        start = 0

        for end in range(len(s)):
            if s[end] not in state:
                state.add(s[end])
            else:
                valid = False
                while not valid:
                    state.remove(s[start])
                    start += 1
                    if s[end] in state:
                        continue
                    else:
                        state.add(s[end])
                        valid = True

            if len(state) > length:
                length = len(state)
        return length