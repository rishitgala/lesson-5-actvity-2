actualcost = float(input("pls enter the actual cost: "))
salecost = float(input("pls enter the sale amount: "))
if(salecost > actualcost):
    amount = salecost - actualcost
    print("total profit = {0}".format(amount))
else:
    print("no profit !")    