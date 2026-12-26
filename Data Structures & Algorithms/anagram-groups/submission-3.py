class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word in hashMap:
                hashMap[sorted_word].append(word)
            else:
                hashMap[sorted_word] = [word]
        output_list = []
        for item, value in hashMap.items():
            output_list.append(value)
        return output_list