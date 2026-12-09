class Solution:
    def maxProfit(self, price: list[int]) -> int:
        left = 0
        right = 1
        max_profit = 0

        while right < len(price):
            if price[right] > price[left]:
                profit = price[right] - price[left]
                max_profit = max(max_profit, profit)
            else:
                left = right 
            
            right += 1

        return max_profit

if __name__ == "__main__":
    sol = Solution()

    print(sol.maxProfit([7,1,5,3,6,4]))
    print(sol.maxProfit([7,6,4,3,1]))
