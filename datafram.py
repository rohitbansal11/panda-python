import pandas as pd

print('Pandas Version:',pd.__version__)


data = {
    "cars": ["BMW", "Volvo", "Ford"],
    "passings": [3, 7, 2]
}

myVar=pd.DataFrame(data)
print(myVar)

print(myVar.loc[0])


print('--------------------------------')


#  Named Indexes

data = {
    "cars": ["BMW", "Volvo", "Ford"],
    "passings": [3, 7, 2]
}

myVar=pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(myVar)

# Locate Named Indexes
print(myVar.loc["day1"])


print('--------------------------------')










































































