# def minimum(*nums):
#     min = nums[0]
#     for i in nums:
#         if i>min:
#             min = i
#     print("Minimum no is :", min)
def minimum(*nums):
    min = nums[0]
    for i in nums:
        if i<min:
            min = i
    print("Minimum no is :", min)

minimum(11,22,33)
minimum(4,5,7,623,45,72)