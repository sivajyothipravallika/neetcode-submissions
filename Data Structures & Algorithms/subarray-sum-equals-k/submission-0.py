class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        current_sum = 0
        # Base case: empty prefix sum of 0 has been seen once (handles subarrays starting at index 0)
        prefix_counts = {0: 1}

        for num in nums:
            current_sum += num

            # Check how many earlier prefixes satisfy: current_sum - old_sum == k
            needed_sum = current_sum - k
            if needed_sum in prefix_counts:
                count += prefix_counts[needed_sum]

            # Record current_sum AFTER checking so k == 0 doesn't count an empty subarray
            prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1

        return count