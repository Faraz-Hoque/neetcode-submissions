class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        #key -> value
        #fruitType -> countInBasket
        count = collections.defaultdict(int)
        l,total,res = 0,0,0

        for r in range(len(fruits)):
            right = fruits[r]   #fruits[r] is the key of the hash table
            #every time we get that fruit, increment count of that fruit
            count[right] += 1  
            total +=1 

            #validating window
            while len(count) > 2:
                #start popping from the left
                left = fruits[l] #key 
                count[left] -= 1 #decrement count of that fruit
                total -= 1       #decrement total fruits

                #if count of a fruit becomes 0
                if not count[left]:
                    #remove the key from the hashmap
                    count.pop(left)

                l += 1        #move left one step forward
            res = max(res, total)
        return res