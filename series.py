import pandas as pd 


print('Pandas Version:',pd.__version__)


# Series

a=[1,2,3,4,5,6,7,8,9,10]

myvareable = pd.Series(a)

print(myvareable)

print('--------------------------------')

# Labels

print(myvareable[0])

# Create Labels

myaara=['BMW','Volvo','Ford']

mycreateLable = pd.Series(myaara, index = ["car1", "car2", "car3"])

print(mycreateLable)
print(mycreateLable['car1'])

print('--------------------------------')

# Key/Value Objects as Series

calories = {"day1": 420, "day2": 380, "day3": 390}


mykeyvalue = pd.Series(calories)

print(mykeyvalue)

print(mykeyvalue['day1'])


mykeyvalue2 = pd.Series(calories, index = ["day1", "day2"])

print(mykeyvalue2)

print(mykeyvalue2['day1'])

print('--------------------------------')























































