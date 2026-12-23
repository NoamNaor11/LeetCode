class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # with count we'll create a coded key of its alphabethical order (immutable by making it a tuple later)
        count = [0] * 26
        groups = {}
        for i in range(len(strs)):
            for j in range(len(strs[i])):
                count[ord(strs[i][j]) - ord('a')] += 1
            key = tuple(count)
            count = [0] * 26
            # adding the key if we didn't add it yet
            if key not in groups:
                groups[key] = []
                # appending the string to dict
            groups[key].append(strs[i])
            # returning the dict in list form
        return list(groups.values())
