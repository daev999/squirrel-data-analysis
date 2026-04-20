import pandas

data = pandas.read_csv("squirrel_data.csv")
fur_column = data["Primary Fur Color"]
print(fur_column)



