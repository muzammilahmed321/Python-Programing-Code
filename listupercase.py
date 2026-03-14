fruits=["apple","banana","cherry","kiwi","mango"]
#convert list in to upppercase
fruits=[fruit.upper() for fruit in fruits]
#it will return first character of each fruit
fruit_char=[fruit[0] for fruit in fruits]

print(fruit_char)