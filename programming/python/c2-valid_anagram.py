class Solution:

    def valid_anagram(self, strs1, strs2):
        if len(strs1) != len(strs2):
            return False
        
        s1 = sorted(strs1)
        s2 = sorted(strs2)

        for i, c in enumerate(s1):
            if c != s2[i]:
                return False

        return True

    def valid_anagram2(self, strs1, strs2):
        if len(strs1) != len(strs2):
            return False

        counts={}

        for _, c in enumerate(strs1):
            counts[c] = counts.get(c, 0) + 1

        for _, c in enumerate(strs2):
            if c not in counts:
                return False

            counts[c] -= 1

            if counts[c]<0:
                return False

        return True

    def valid_anagram3(self, strs1, strs2):
        if len(strs1) != len(strs2):
            return False

        counts = [0] * 26

        for _, c in enumerate(strs1):
            counts[ord(c) - ord('a')] += 1

        for _, c in enumerate(strs2):
            counts[ord(c) - ord('a')] -= 1

            if counts[ord(c) - ord('a')]<0:
                return False

        return True
        
    def solution(self, strs1, strs2):
        print("\"%s\" and \"%s\" are valid anagrams : %s" %(strs1, strs2, ("True" if self.valid_anagram(strs1, strs2) else "False")))
        print("\"%s\" and \"%s\" are valid anagrams : %s" %(strs1, strs2, ("True" if self.valid_anagram2(strs1, strs2) else "False")))
        print("\"%s\" and \"%s\" are valid anagrams : %s" %(strs1, strs2, ("True" if self.valid_anagram3(strs1, strs2) else "False")))

if __name__ == "__main__":
    s = Solution()

    s1 = "racecar" 
    t1 = "carrace"

    s.solution(s1, t1)
