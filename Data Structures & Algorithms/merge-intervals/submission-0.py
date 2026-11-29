class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        output = []
        intervals.sort()

        for i in range(len(intervals)):
            if len(output) == 0 or \
            output[-1][1] < intervals[i][0]:
                output.append(intervals[i])
            else:
                output[-1][1] = max(intervals[i][1], output[-1][1])

        return output
                