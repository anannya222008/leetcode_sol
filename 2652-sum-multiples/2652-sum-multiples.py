class Solution(object):
    def sumOfMultiples(self, n):
        """
        :type n: int
        :rtype: int
        """
        def sum_div(k):
            m = n // k
            return k * m * (m + 1) // 2

        return (
            sum_div(3)
            + sum_div(5)
            + sum_div(7)
            - sum_div(3 * 5)
            - sum_div(3 * 7)
            - sum_div(5 * 7)
            + sum_div(3 * 5 * 7)
        )