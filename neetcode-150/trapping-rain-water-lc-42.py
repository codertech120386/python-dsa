class Solution(object):
    @staticmethod
    def trapping_rain_water(height):
        res = 0
        if not height:
            return res

        left, right = 0, len(height) - 1
        max_left, max_right = height[left], height[right]

        while left < right:
            if max_left < max_right:
                left += 1
                max_left = max(max_left, height[left])
                res += max_left - height[left]
            else:
                right -= 1
                max_right = max(max_right, height[right])
                res += max_right - height[right]

        return res


# h = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
h = [4, 2, 0, 3, 2, 5]
# h = [5, 5, 1, 7, 1, 1, 5, 2, 7, 6]

print(Solution.trapping_rain_water(h))
