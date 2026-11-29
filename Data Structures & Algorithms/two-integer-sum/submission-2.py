class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in dic:
                return [dic[diff], i]
            dic[num] = i

        '''
        dic = {}
        for i, num in enumerate(nums):
            dic[num] = i
        
        for j in range(len(nums)):
            diff = target - nums[j]
            if diff in dic and dic[diff] != j:
                return [j, dic[diff]]'''


        '''A = []
        for i, num in enumerate(nums):
            A.append([num, i])
        
        A.sort()
        i, j = 0, len(nums)-1
        while i<=j:
            current = A[i][0]+A[j][0]
            if current == target:
                return [min(A[i][1], A[j][1]), max(A[i][1], A[j][1])]
            if current < target:
                i+=1
            else:
                j-=1'''
