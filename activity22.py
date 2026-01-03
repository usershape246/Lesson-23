#Activity 1:
num1 = [1,2,3]
num2 = [4,5,6]

result = map(lambda x, y: x + y, num1, num2)
print("Addition of two lists:")
print(list(result))


nums = [1,2,3,4,5]
def sq(n):
    return n*n
square = list(map(sq, nums))
print("Square numbers in a list:")
print(square)


#Activity 2:
l1 = [60,30,20]
l2 = [40,70,10]

for x, y in zip(l1, l2[::-1]):
    print(x, y)


stocks = ["reliance", "infoys", "tcs"]
prices = [2154,9836,5893]

new_dict = {stocks: prices for stocks,
            prices in zip(stocks, prices)}
print("\n{}", format(new_dict))


#Activity 3:

for i in range(10):
    if i == 5:
        print(exit)
        exit()
    print(i)