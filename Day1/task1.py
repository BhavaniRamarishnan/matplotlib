# sales = [12000, 0, 8500, 15000, -200, 9800]
# Create variables of every type: int, float, str, list, dict, set and tuple, and print each value with its type()
# Loop through the sales list below using a for loop
# Use continue to skip zero or negative values and print Skipped invalid value <x>
# Keep a running total and use break to stop as soon as the total goes above 30000
# Use if/elif/else to print Target reached or Target not reached after the loop

#1
int_val=12000
print(int_val,type(int_val))

float_val=8500.50
print(float_val,type(float_val))

str_val="sales target"
print(str_val,type(str_val))

list_val=[12000, 0, 8500, 15000, -200, 9800]
print(list_val,type(list_val))

tuple_val=(12000, 0, 8500, 15000, -200, 9800)
print(tuple_val,type(tuple_val))

set_val={12000,8500,-200,8500}
print(set_val,type(set_val))

dict_val={"region":"south","sales":9800,"target":12000}
print(dict_val,type(dict_val))

#2
list_val=[12000, 0, 8500, 15000, -200, 9800]
for i in list_val:
    print(i)

#3   
sales = [12000, 0, 8500, 15000, -200, 9800]
for x in sales:
    if x<=0:
        print("skipped value", x)
        continue
    print("valid values", x)

#4
sales = [12000, 0, 8500, 15000, -200, 9800]
total = 0
for value in sales:
    if value <=0:
        continue
    total=total+value
    print("added:",value)
    print("total values:", total)
    if total>30000:
        print("total exceeded 30000. stopping loop.")
        break

#5
sales = [12000, 0, 8500, 15000, -200, 9800]
total=0
for value in sales:
    if value<=0:
        print("skipped invalid values:",value)
        continue
    total=total+value
    print("running total:",total)
    if total > 30000:
        print("target reached")
    elif total == 30000:
        print("target reached exactly")    
    else:
        print("target not reached") 

        
   




