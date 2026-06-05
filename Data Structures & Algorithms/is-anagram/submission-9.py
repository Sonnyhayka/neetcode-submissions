class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        '''
        Base case:
        Return false if no anagram

        Intial:
        Loop through s, append
        Loop through t, append
        if all found. Return true

        '''
        # Base case
        if len(s) != len(t):
            return False

        #Empty dictionaries
        count_s = {}
        count_t = {}

        for char in s:
            if char not in count_s:
                count_s[char] = 1
            else:
                count_s[char] = count_s[char] + 1

        for char in t:
            if char not in count_t:
                count_t[char] = 1
            else:
                count_t[char] = count_t[char] + 1
        
        return count_s == count_t 

        