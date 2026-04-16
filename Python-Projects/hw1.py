# Nick Baillargeon
# Cite any sources you used to help with the homework including TAs and classmates

def last_4_doubled(string):
    """
    Given a string, return a new string made of 2 copies of the last 4 characters of the original string.
    The string length will be at least 4.
    """
    # Your code here
    #Use Print to debug, return final solution
    return string[-4:] * 2 #By slicing the string, get last 4 characters of string, multiplying makes 2 copies of them.

def has_789(nums):
    """
    Given an list of ints, return True if the sequence of numbers
    7, 8, 9 appears in the list somewhere. 7, 8, 9 must occur in order.
    """
    # Your code here
    i = 0 #start at the first index of the list.
    while i < len(nums): #loop through list
        if nums[i] == 7: #Check if current number is a 7
            j = i + 1 #Move onto the next index
            # allow multiple 7s at the start
            #skip over addition 7s
            while j < len(nums) and nums[j] == 7: 
                j += 1
            #Check if next number is an 8
            if j < len(nums) and nums[j] == 8:
                j += 1 #move onto next index
            #Check if next number is a 9
                if j < len(nums) and nums[j] == 9:
                    return True #Found 7,8,9 in order
        i += 1 #move to next starting position
    return False #Finished loop, no 7,8,9 found. 
    
def count_x_o(string):
    """
    Return the number of times that the string "x-o" appears anywhere in the given string,
    except we'll accept any character for the '-', so "xao", "xbo", etc. count.
    """
    # Your code here
    count = 0 #intialize a counter to track how many x-o patterns there are 
    for i in range(len(string)-2): #loop for string, stopping at two positions before the end
        if string[i] == 'x' and string[i+2] == 'o': #check if position i is x, and position i+2 is o
            count +=1 #if pattern found, increment
    return count #return total count of x-o pattern
    
def samesunmoon(string):
    """
    Return True if the string "sun" and "moon" appear the same number of times in the given string.
    *** This can be simplified using a Python string method ***
    """
    # Your code here
    return string.count("sun") == string.count("moon") #Compare two counts of sun and moon in a string, return True if equal.

def trimmed_average(nums):
    """
    Return the "trimmed" average of a list of ints, which is the mean average of the
    values, except ignoring the largest and smallest values in the list. If there are
    multiple copies of the smallest value, ignore just one copy, and likewise for the largest value.
    Use floor division to produce the final average. You may assume that the list is length 3 or more.
    """
    # Your code here
    trimmed = list(nums) #copy of list 
    trimmed.remove(min(trimmed)) #remove smallest value from the list
    trimmed.remove(max(trimmed)) #remove largest value from list
    return sum(trimmed) // len(trimmed) # Calculate trimmed average

# Test functions - Do not modify these.
assert last_4_doubled("HelloThere") == 'herehere', 'last_4_doubled("HelloThere") expected ereere'
print("Test 1 for last_4_doubled passed")
assert last_4_doubled("abcdefgh") == 'efghefgh', 'last_4_doubled("abcdefgh") expected efghefgh'
print("Test 2 for last_4_doubled passed")
assert last_4_doubled("ComputerScience") == 'enceence', 'last_4_doubled("ComputerScience") expected enceence'
print("Test 3 for last_4_doubled passed")
print("-" * 20)

assert has_789([7, 7, 8, 9, 7]) is True, '[7, 7, 8, 9, 7] has 789'
print("Test 1 for has_789 passed")
assert has_789([7, 7, 8, 1, 9]) is False, '[7, 7, 8, 1, 9] does not have 789'
print("Test 2 for has_789 passed")
assert has_789([7, 7, 8, 7, 8, 9]) is True, '[7, 7, 8, 7, 8, 9] has 789'
print("Test 3 for has_789 passed")
print("-" * 20)

assert count_x_o("x-ox_ox.o") == 3, 'x-ox_ox.o has 3'
print("Test 1 for count_x_o passed")
assert count_x_o("xxox.o") == 2, 'xxox.o has 2'
print("Test 2 for count_x_o passed")
assert count_x_o("xrooo") == 1, 'xrooo has 1'
print("Test 3 for count_x_o passed")
print("-" * 20)

assert samesunmoon("sunmoon") is True, 'sunmoon has same sun/moon count'
print("Test 1 for samesunmoon passed")
assert samesunmoon("sunlightmoon") is True, 'sunlightmoon has same sun/moon count'
print("Test 2 for samesunmoon passed")
assert samesunmoon("sunmoonmoon") is False, 'sunmoonmoon does not have same sun/moon count'
print("Test 3 for samesunmoon passed")
print("-" * 20)

assert trimmed_average([1, 2, 3, 4, 100]) == 3, 'average [1, 2, 3, 4, 100] is 3'
print("Test 1 for trimmed_average passed")
assert trimmed_average([1, 1, 5, 5, 10, 8, 7]) == 5, 'average [1, 1, 5, 5, 10, 8, 7] is 5'
print("Test 2 for trimmed_average passed")
assert trimmed_average([-10, -4, -2, -4, -2, 0]) == -3, 'average [-10, -4, -2, -4, -2, 0] is -3'
print("Test 3 for trimmed_average passed")
print("-" * 20)
print("All tests passed! Great job!")