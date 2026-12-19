class Solution:

    def encode(self, strs: List[str]) -> str:
        output = []
        for word in strs:
            output.append(str(len(word)) + "#" + word)
        return "".join(output)


    def decode(self,s: str) -> List[str]:
        n = 0 #length of the next string
        output = [] #ouput array of strings
        char = [] #building a string of num num until it reaches hashtag
        i = 0
        while i < len(s): 
            char.append(s[i])
            if s[i] == "#": 
                char.pop() 
                n = int("".join(char)) 
                output.append("")   
                output[len(output) - 1] += (s[i + 1:i + n + 1]) 
                i += n + 1
                char = []
            else:
                i += 1
        return output

