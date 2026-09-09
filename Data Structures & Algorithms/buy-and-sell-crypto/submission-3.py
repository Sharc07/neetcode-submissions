class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = prices[0]
        maxProfit = 0

        for i in range(1, len(prices)):
            profit = prices[i] - min
            if profit > maxProfit:
                maxProfit = profit
            
            if prices[i] < min:
                min = prices[i]
        
        return maxProfit
            
    


        
            
            
                
