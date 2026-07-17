nums=[2,-5,3,4,-1,6,-3]
print("full array:",nums)
print()
print("some subarrays")
print("[0:2]=",nums[0:2],sum(nums[0:2]))
print("[2:6]=",nums[2:6],sum(nums[2:6]))
print("[3:7]=",nums[3:7],sum(nums[3:7]))

print("running sum trace")
running=0
for num in nums:
    running=+nums
    if running<0:
        print(f"{num}->sum={running}")
        print()
        running =0
        best=0
        for num in nums:
            running+= num
            if running<0:
                running=0
            if running>best:
                best=running
    print("Array:",nums)
    print("max subarray sum:",best)
    print()
hard=[91,2,3,-4,5,-22,-4,25,2,-9]
running=0
best=0
for num in hard:
    running+=num
    if running<0:
        running=0
    if running>best:
        best=running
        print("array:",hard)
        print("max subbarray sum:",best)




