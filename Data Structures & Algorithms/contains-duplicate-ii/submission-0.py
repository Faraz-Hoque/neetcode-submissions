class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        seen = set()
        #initializing the lower bound of the window
        l = 0
        # let r be the upper bound
        for r in range(len(nums)):
            #case 1: window size exceeds k
            if r - l > k :
                #remove the lower bound from seen and start fresh
                seen.remove(nums[l])
                l += 1
            #case 2: duplicate found
            if nums[r] in seen:
                return True
            
            # add r to seen every time 
            seen.add(nums[r])

        #if no duplicate found in whole array
        return False