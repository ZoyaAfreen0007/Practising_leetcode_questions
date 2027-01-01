'''Q.1.You are given an integer timer representing the remaining time (in seconds) on a traffic signal.
The signal follows these rules:

If timer == 0, the signal is "Green"
If timer == 30, the signal is "Orange"
If 30 < timer <= 90, the signal is "Red"
Return the current state of the signal. If none of the above conditions are met, return "Invalid".'''

class Solution:
    def trafficSignal(self, timer: int) -> str:
      if timer == 0:
        return "Green"  
      elif timer== 30:
        return "Orange"
      elif 30 < timer <= 90:
        return "Red"
      else:
        return "Invalid"
        
'''Q.02- You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.
Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order. Return k.
Only the first k elements of nums are checked. The remaining elements can have any value, and you do not need to change the length of the array.'''

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums)==0:
            return 0
        k = 1
        
        for i in range (1, len(nums)):
            if nums[i] != nums[k-1]:
                nums[k] = nums [i]
                k += 1
        return k
        


'''Given an integer x, return true if x is a palindrome, and false otherwise.'''
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        
        original = x              # x =123
        reverse = 0

        while x>0:
            rem = x %10                     # rem = 3
            reverse = reverse * 10 + rem       # rev = 3
        
            x = x//10                        

        if original == reverse:
            return True
        else:
            return False
 
'''A distinct string is a string that is present only once in an array.Given an array of strings arr, and an integer k, return the kth distinct string present in arr. If there are fewer than k distinct strings, return an empty string "".
Note that the strings are considered in the order in which they appear in the array.'''
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count= {}
        for i in arr:
            if i in count:
                count[i] +=1    
            else:
                count[i] = 1
        for i in arr:
            if count[i] ==1:
                k -=1
            if k == 0:
                return i
        return ""

'''Write a function to find the longest common prefix string amongst an array of strings.If there is no common prefix, return an empty string "".'''
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        
        prefix = strs[0]
        
        for word in strs:
            while not word.startswith (prefix):
                prefix = prefix [:-1]
        return prefix

 '''You are given two positive integers low and high.An integer x consisting of 2 * n digits is symmetric if the sum of the first n digits of x is equal to the sum of the last n digits of x. Numbers with an odd number of digits are never symmetric.
Return the number of symmetric integers in the range [low, high].'''

class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        count = 0
        for num in range (low, high+1):
            s = str(num)
            if len(s) % 2 != 0:
                continue
        
            mid= len(s) // 2        
            first = 0
            second= 0

            for digit in s[mid:]:
                first += int(digit)
            for digit in s[:mid]:
                second += int(digit)
            
            if first == second:
                count+=1
        return count








