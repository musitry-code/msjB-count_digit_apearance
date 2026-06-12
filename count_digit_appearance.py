class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        count=0
        for i in range(len(nums)):
            nums[i]=str(nums[i])
            for j in range(len(nums[i])):
                if str(digit)==nums[i][j]:
                    count+=1
        return(count)
      
