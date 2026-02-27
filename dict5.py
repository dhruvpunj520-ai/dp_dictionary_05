price={"Cream biscuits":60,"Aaloo sev bhujia":20,"Potato chips":20,"Bourvita powder":30,
       "Pizza Base":80,"Pizza sause":40,"Cheese":25,"Yippe noodles":90}
Quantity={"Cream biscuits":6,"Aaloo sev bhujia":8,"Potato chips":4,"Bourvita powder":6,
       "Pizza Base":2,"Pizza sause":3,"Cheese":10,"Yippe noodles":1}
print(price)
print(Quantity)
total=0
for i in price:
    total=total+price[i]*Quantity[i]
print("Total bill: ",total)    
