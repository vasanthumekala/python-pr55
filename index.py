m = input()
kth_small = int(input())
n = m.split(',')

list_a = []
for i in n:
    list_a += [int(i)]

small_list = sorted(list_a)
kth_small_number = small_list[kth_small-1]
print(kth_small_number)

#finding the kth smallest number in a list of numbers.
# The user inputs a comma-separated list of numbers and the value of k, and the program outputs the kth smallest number from the list.