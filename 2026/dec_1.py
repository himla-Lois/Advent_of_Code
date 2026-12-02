# NOTE: No AI was used, this is only to practice my coding skills and for fun hence I made a strict rule to address when I've used AI and why. 
# I did uses sources like stack overflow or geeksforgeeks to lookup data structures, functions etc...

# input: you get a list of ID number
# return the product of the 3 most common numbers

#exhange max to min to answer most common least common

import math

# Open the file in read mode
with open('input_dec1.txt', 'r') as file:
    # Read all lines into a list
    lines = file.readlines()

list_of_numbers = list(map(int, lines))

# i want to have the three most frequent numbers w/o going for-loop about it
# using hashmaps


def get_container_ID(list_input):

    most_common_list = []

    for i in range(3):
        common =  max(set(list_input), key=list_input.count) #checks for most common
        most_common_list.append(common)
    
        list_input = list(filter(lambda x: x != common, list_input)) #removes the common number from list

    return math.prod(most_common_list)


print(get_container_ID(list_of_numbers))
