import pandas

data = pandas.read_csv("squirrel_data.csv")
fur_column = data["Primary Fur Color"]

gray_count = len(data[fur_column == "Gray"])
black_count = len(data[fur_column == "Black"])
cinnamon_count = len(data[fur_column == "Cinnamon"])

squirrel_count = pandas.DataFrame({
    "Fur Color": ["Gray", "Black", "Cinnamon"],
    "Count": [gray_count, black_count, cinnamon_count],
})
squirrel_count.to_csv("squirrel_count.csv")



