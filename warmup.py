lipsticks = [
    {"name": "Matte Lipstick", "brand": "MAC", "shade": "Ruby Woo", "price": 22.0},
    {"name": "Matte Revolution", "brand": "Charlotte Tilbury", "shade": "Pillow Talk", "price": 27.0},
    {"name": "Lasting Finish", "brand": "Rimmel", "shade": "Heather Shimmer", "price": 5.99},
    {"name": "Rouge Dior", "brand": "Dior", "shade": "999", "price": 38.0},
    {"name": "Lip Glow", "brand": "Dior", "shade": "Rosewood", "price": 32.0},
]

# 1. loop, total_value(items)
def total_value_for(items):
    total = 0
    # for loop
    for i in items:
        total += i["price"]
    return total

def total_value_items_sum(items):
    # using python's built in sum
    return sum(item["price"] for item in items)

# 2. list comprehension
def expensive_names(items):
    return [item["name"] for item in items if item["price"]>25]

# 3. dictionaries
def count_by_brand(items):
    cDict = {}
    # returns a dict, how many liptsticks each brand has
    for i in items:
        brand = i["brand"]
        # check if that brand is in the dictionary
        if brand in cDict:
            #add to the dictionary this brand
            cDict[brand] += 1
        else:
            cDict[brand] = 1

    return cDict

# 4. classes
class Lipstick:
    def __init__(self, name, brand, shade, price):
        #5. excpetions
        if price < 0:
                raise ValueError("Price shouldn't be negative!")
        
        self.name = name
        self.brand = brand
        self.shade = shade
        self.price = price

    def describe(self):
        return f"{self.name}, by {self.brand} £{self.price:.2f}"

    
try:
    bad = Lipstick("Test", "Mac", "Test Shade", -5)
except ValueError as error:
    print("couldn't create it:", error)

print(total_value_for(lipsticks))

