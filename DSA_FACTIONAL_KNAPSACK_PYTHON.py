# FRACTIONAL KNAPSACK
def fractional_knapsack(items,price,cap):
    n=len(items)

    items = [(price[i],items[i],price[i]//items[i]) for i in range(n)]

    for i in range(n):
        for j in range(i+1,n):
            if items[i][2] < items[j][2]:
                items[i],items[j] = items[j],items[i]
    profit = 0.0
    for price,items,perkgprice in items:
        if cap >= items:
            cap -=items
            profit += price
        else:
            profit += perkgprice*cap
    print("Total profit=",profit)

price = [24,21,12,10]
items = [7,3,4,5]
cap = 20
fractional_knapsack(items, price, cap)
