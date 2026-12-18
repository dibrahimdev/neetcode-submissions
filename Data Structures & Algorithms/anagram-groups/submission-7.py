class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = {}
        for word in strs:
            label = "".join(sorted(word))
            if label not in count:
                count[label] = []
            count[label].append(word)
        return list(count.values())
        


        