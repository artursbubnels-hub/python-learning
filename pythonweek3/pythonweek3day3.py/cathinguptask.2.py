temperatures = [22, 25, 19, 30, 27, 21, 18, 32]
highest = temperatures[0]
lowest = temperatures[0]

for temp in temperatures:

    if temp > highest:
        highest = temp
   
    if temp < lowest:
        lowest = temp

print("Highest:", highest)  
print("Lowest:", lowest)    

print("Average:", sum(temperatures) / len(temperatures))
print("range:", highest - lowest)