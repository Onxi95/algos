class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for index, tmp in enumerate(temperatures):
            while stack and stack[-1][1] < tmp:
                prev_idx, prev_tmp = stack.pop()
                result[prev_idx] = index - prev_idx
            stack.append((index, tmp))


        return result