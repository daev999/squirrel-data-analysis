import pandas

data = pandas.read_csv("squirrel_data.csv")
fur_column = data["Primary Fur Color"]

gray_count = len(data[fur_column == "Gray"])
black_count = len(data[fur_column == "Black"])
cinnamon_count = len(data[fur_column == "Cinnamon"])

print(cinnamon_count)



