class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        1) O(nlogn) time
        
        s_sorted = sorted(s)
        t_sorted = sorted(t)
        if (len(s) != len(t)):
                return False
        for i in range(len(s)):
            if (s_sorted[i] != t_sorted[i]):
                return False
        return True

        """
        """
        2) O(n) time.
        first create two dictionaries. Then for each letter, add it to the dict as the key
        while the value is the number of the same letters in the corresponding string, do for both 't' and 's'.
        Then for each key in 's', return False only if the letter doesn't exists as key in 't' OR
        it exists but not as many in 't'.
        Due to the first condition, more letters in 't' implies less of another letter in 't' than in 's'.
        
        """
        if (len(s) != len(t)):
            return False

        dict_s = {}
        dict_t = {}

        for i in range(len(s)):
            if s[i] not in dict_s:
                dict_s[s[i]] = 1
            else:
                dict_s[s[i]] += 1
            if t[i] not in dict_t:
                dict_t[t[i]] = 1
            else:
                dict_t[t[i]] += 1


        for item in (dict_s):
            if item not in dict_t or dict_s[item] != dict_t[item]:
                return False
        return True
