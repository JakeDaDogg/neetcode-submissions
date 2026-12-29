class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        inc = 1
        for i in range(len(digits) - 1, -1, -1):
            num = int(digits[i]) + inc 
            if num >= 10:
                inc = 1
                digits[i] = str(num - 10)
            else:
                digits[i] = str(num)
                inc = 0
        if inc == 1:
            new_d = [1] * len(digits)
            new_d[1:] = digits
            return new_d
        else:
            return digits

            
