class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l, r = 0, 0;
        dup = set()
        for n in nums:
            if (r - l > k):
                dup.remove(nums[l])
                l += 1
            if (n in dup):
                return True
            dup.add(n)
            r += 1

        return False;