class Solution:

    def encode(self, strs: List[str]) -> str:
        output_string = ""
        for word in strs:
            length_of_word = len(word)
            output_string += str(length_of_word) + "#" + word
        return output_string
    def decode(self, s: str) -> List[str]:
        output_list, i = [], 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            word = s[j+1: j + 1 +length]
            output_list.append(word)
            i = j + 1 + length
        return output_list
                
