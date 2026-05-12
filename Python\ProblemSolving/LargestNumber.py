class Main:

    #method that finds max
    def findLargest(self, nums):

        largest = nums[0]

        for num in nums:
            if num > largest:
                largest = num
        
        return largest
    
    def main(self):
        
        numbers = [10, 45, 7, 99, 23, 67]

        result = self.findLargest(numbers)

        print("Largest number:", result)

object = Main()
object.main()
    