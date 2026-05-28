import sys
from typing import List

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        result = sys.maxsize
        total = 0
        i = 0
        for j in range(0,len(nums)):      
            total += nums[j]
            while total >= target:   
                total -= nums[i]
                length = j - i + 1
                i += 1  
                result = min(result,length)
        return 0 if result==sys.maxsize else result
                
# 测试用例
if __name__ == "__main__":
    solution = Solution()
    target = 7
    nums = [2, 3, 1, 2, 4, 3]
    
    # 执行测试
    result = solution.minSubArrayLen(target, nums)
    
    # 输出结果
    print(f"测试用例: target={target}, nums={nums}")
    print(f"代码返回结果: {result}")
    print(f"预期正确结果: 2")
