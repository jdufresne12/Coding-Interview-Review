class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                ans[prev] = i - prev
            
            stack.append(i)

        return ans


if __name__ == "__main__":
    sol = Solution()

    temperatures = [73,74,75,71,69,72,76,73]
    print(sol.dailyTemperatures(temperatures))

    temperatures = [30,40,50,60]
    print(sol.dailyTemperatures(temperatures))

    temperatures = [30,60,90]
    print(sol.dailyTemperatures(temperatures))