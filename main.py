# input is list of tuples , tuples of strings
# output is list of the top 2 varied chefs
# determine the varied chefs by counting the ingredients they use 
# need counter variable ? to store number of ingredients and compare
# matrix again -> nested loop 
# we know the positions have meaning - recipe name, chef name, ingredients
# output is a list of ingredients total - append each ingredient to a new list once u determine its the most
# dictionary to store chefs and ingredients

def most_varied(recipes):
  chefs = {}

  for row in recipes:
    chef_name = row[1]
    ingredients = row[2]

    if chef_name not in chefs:
      chefs[chef_name] = set()

    for ingredient in ingredients:
      chefs[chef_name].add(ingredient)

    chef_counts = []

    for chef, ingredients in chefs.items():
      count = len(ingredients) 
    
      chef_counts.append((chef, count))



recipes_1 = [
    ("Burrito", "Sam", ("Beef", "Cheese", "Tortilla")),
    ("Hot Dish", "Amy", ("Tater tots", "Chicken Cream", "Cheese", "Pepper")),
    ("Stew", "Xinting", ("Beef", "Onion", "Tomato", "Carrot")),
    ("Taco", "Sam", ("Tortilla", "Cheese", "Beef")),
    ("Chalupa", "Sam", ("Tortilla", "Beef", "Cheese")),
    ("Latkes", "Hallie", ("Potato", "Oil")),
    ("Pea Soup", "Xinting", ("Peas", "Onion", "Carrot", "Chicken Stock")),
]
assert most_varied(recipes_1) == [
    ("Xinting", ["Beef", "Carrot", "Chicken Stock", "Onion", "Peas", "Tomato"]), 
    ("Amy", ["Cheese", "Chicken Cream", "Pepper", "Tater tots"])
]

recipes_2 = [
    ("Latkes", "Hallie", ("Potato", "Oil")),
    ("Chalupa", "Sam", ("Tortilla", "Beef", "Cheese")),
]
assert most_varied(recipes_2) == [
    ("Sam", ["Beef", "Cheese", "Tortilla"]),
    ("Hallie", ["Oil", "Potato"])
]

print("All test cases passed!")
print("Finished early? Discuss time & space complexity.")