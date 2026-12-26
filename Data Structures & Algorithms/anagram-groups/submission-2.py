class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_table = {}
        for i in range(len(strs)):
            sort_i = "".join(sorted(strs[i]))
            if sort_i in hash_table:
                hash_table[sort_i].append(strs[i])
            else:
                hash_table[sort_i] = [strs[i]]
        outer_list = []
        for key, values in hash_table.items():
             outer_list.append(values)
        return outer_list