class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in range(len(strs)):
            num = len(strs[i])
            encoded_string += str(num)+"#"+strs[i]
        return encoded_string
    def decode(self, s: str) -> List[str]:
        i = 0
        decoded_list = []
        while i < len(s):
            j = i
            num = ""
            while s[j] != "#":
                num += s[j]
                j += 1
            length = int(num)
            decoded_list.append(s[j+1: j+ length + 1])
            i = j + 1 + length
        return decoded_list