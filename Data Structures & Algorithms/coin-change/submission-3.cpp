class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        vector<int> dp(amount + 1, amount + 1);
        dp[0] = 0;

        for (int n = 1; n < amount + 1; n++) {
            for (int c : coins) {
                if (n >= c) {
                    dp[n] = std::min(dp[n], 1 + dp[n-c]);
                }
            }
        }

        if (dp[amount] != amount + 1) {
            return dp[amount];
        } else {
            return -1;
        }
    }
};
