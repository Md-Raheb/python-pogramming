#Write a program to:

#Print all the products that cost more than $50.
#Count how many such products there are.
#Calculate the total cost of these products.
product = [
    ("Laptop", 800),
    ("Mouse", 25),
    ("Keyboard", 45),
    ("Monitor", 150),
    ("USB Cable", 10),
    ("Headphones", 55),
]
total = 0
count = 0
for products in product:
   name=products[0]
   price=products[1]
   if price>50:
     print(f"{name} - {price}")
     total += price
     count += 1
print(f"Total products costing more than $50: {count}")
print(f"Total cost of products costing more than $50: ${total}")


#Write a program to:
#Print the cities that have a temperature below 20°C.
#Count how many such cities there are.
#Find and print the city with the lowest temperature.

cities = [
    ("New York", 22),
    ("Los Angeles", 18),
    ("Chicago", 15),
    ("Houston", 27),
    ("Phoenix", 35),
    ("Seattle", 16),
]

count=0
lowest_temp_city = None
for city in cities:
    name=city[0]
    temp=city[1]
    if temp<20:
       print(f"{name} - {temp}°C")
       count+=1
    if temp < lowest_temp:
        lowest_temp = temp
        lowest_temp_city = name
print(f"\nNumber of cities below 20°C: {count}")
print(f"City with the lowest temperature: {lowest_temp_city} ({lowest_temp}°C)")