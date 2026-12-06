
# Time: O(n + q) n is the number of days and q is the number of periods
# Space: O(n + q) to store the cumulative positive days and the result for each period
class Solution:
    def youtube_likes(self, likes, dislikes, periods):
        '''
            likes and dislikes for each day
            return an array results where result[i] is the number of positive days during period[i]
        '''
        result = []
        total = []
        curr = 0
        for i in range(len(likes)):
            daysCount = likes[i] - dislikes[i]
            if daysCount > 0:
                curr += 1
            total.append(curr)
        print(total)
        for l, r in periods:
            positiveDays = total[r] - total[l - 1] if l > 0 else 0
            result.append(positiveDays)
        
        return result

likes =    [6, 3, 4, 8, 7, 2, 6, 5, 0, 1]
dislikes = [6, 0, 8, 0, 0, 0, 1, 8, 0, 2]
#          [0, 1, 1, 2, 3, 4, 5, 5, 5, 5]
periods = [[0, 1], [0, 5], [5, 8], [3, 3]]
# [ 1, 4, 2, 1]
sol = Solution()
print(sol.youtube_likes(likes, dislikes, periods))