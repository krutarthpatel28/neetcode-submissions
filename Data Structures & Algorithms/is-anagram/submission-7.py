class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMap = {}
        for i in s:
            if i in hashMap:
                hashMap[i] += 1
            else:
                hashMap[i] = 1
        for j in t:
            if j in hashMap:
                hashMap[j] -= 1
            else:
                hashMap[j] = -1
        # to check if value equals to zero
        for key, value in hashMap.items():
            if value != 0:
                return False
        return True