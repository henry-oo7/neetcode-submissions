class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        output = ""
        
        if not strs:
            return output
    
        for i in range(len(strs[0])):
            letters = set()
            for word in strs:
                if not word or i >= len(word):
                    return output
                letters.add(word[i])
                if len(letters) > 1:
                    return output
            output += letters.pop()
        return output

