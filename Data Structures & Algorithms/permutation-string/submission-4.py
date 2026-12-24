class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # if s1 is longer than s2, then already false
        if len(s1) > len(s2):
            return False

        # array lens 26 since we are fixed to small lowercase chars
        s1Count, s2Count = [0] * 26, [0] * 26

        # first loop, to init the dicts with values for s1 length
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1
        matches = 0

        for i in range(26): # 26 because the code says only lowercase chars
            matches += (1 if s1Count[i] == s2Count[i] else 0)
        
        l = 0
        # second loop from s1 lenght, as we already filled for first s1 values
        for r in range(len(s1), len(s2)): 
            if matches == 26: #initial check 
                return True

            # increment right value and add it in window
            index = ord(s2[r]) - ord('a')
            s2Count[index] += 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]:
                matches -= 1

            # decrement left value and remove from window
            index = ord(s2[l]) - ord('a')
            s2Count[index] -= 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] - 1 == s2Count[index]:
                matches -= 1
            l += 1

        return matches == 26 # for the last check which second loop does not cover

        