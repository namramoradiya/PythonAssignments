

nums=[]


def push(num):
    nums.append(num)


def pop():
    if nums:
        return nums.pop()

def get_min():
    return min(nums)


push(3)
push(5)
print(nums)
print(get_min())  # Should print 3
print(pop())
push(2)
push(1)
print(nums)