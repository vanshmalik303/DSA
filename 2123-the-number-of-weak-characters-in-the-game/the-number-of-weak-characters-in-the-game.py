class Solution:
    def numberOfWeakCharacters(self, properties: list[list[int]]) -> int:

        properties.sort(key = lambda x:(-x[0],x[1]))
        max_defence = 0
        count = 0

        for i in range(len(properties)):

            defence = properties[i][1]
            attack = properties[i][0]

            if defence < max_defence:
                count+=1
            else:
                max_defence = defence
        return count