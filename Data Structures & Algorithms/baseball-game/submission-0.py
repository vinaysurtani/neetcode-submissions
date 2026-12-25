class Solution:
    def calPoints(self, operations: List[str]) -> int:
        res = 0
        output = []
        for op in operations:
            if op == "+":
                output.append(int(output[-1]) + int(output[-2]))
            elif op == "D":
                output.append(2*int(output[-1]))
            elif op == "C":
                output.pop()
            else:
                output.append(int(op))
        for o in output:
            res += int(o)
        return res