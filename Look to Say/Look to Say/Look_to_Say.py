# Andrew Stein
# 5/24/2022
# The purpose of this program is to give the user a specified value in a look and say puzzle

intinput = int(input("Please enter what number you wish to have: "))

for i in range(intinput):
    
    if intinput == 1:
        strsequence = "1"

    else:
        print("2")

print(strsequence)
#Test Cases
#5: 111221
#
#8: 1113213211
#
#20: 1312113211
#
#30: 2113112211