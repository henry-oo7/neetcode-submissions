class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        outcome = [] #list of groups of words
        value = {} #signature is key and index of word in outcome is value
        for word in strs: #loop through each word
            compare = [0] * 26 # for each word create an empty signature to fill in
            for letter in word: #for each letter
                l = ord(letter) - ord('a') # match each letter to 0 -26
                compare[l] += 1 #change that index from 0-26 to a number 1
            if tuple(compare) not in value:
                outcome.append([])
                value[tuple(compare)] = len(outcome) - 1
            outcome[value[tuple(compare)]].append(word)
        return outcome
