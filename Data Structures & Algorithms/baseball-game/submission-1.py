class Solution:
    def calPoints(self, operations: List[str]) -> int:
        sub_result = []
        for symbol in operations:
            if symbol == "+":
                sub_result.append(sub_result[-1] + sub_result[-2])
            elif symbol == 'D':
                sub_result.append(sub_result[-1] * 2)
            elif symbol == "C":
                sub_result.pop()
            else:
                sub_result.append(int(symbol))
        result = 0
        for num in sub_result:
            result += num
        return result
        