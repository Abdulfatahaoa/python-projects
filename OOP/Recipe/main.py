class Recipe:
    def __init__(self, recipe_name,ingreditents,cooking_time,cooking_instructions):
        self.recipe_name = recipe_name
        self.ingreditents = ingreditents
        self.cooking_time = cooking_time
        self.cooking_instructions = cooking_instructions


def cooking():
    recipe_name = input("enter recipe name")
    ingreditents = input("enter ingreditents")
    cooking_time = input("enter cooking time")
    cooking_instructions = input("enter cooking instructions")
    return Recipe(recipe_name,ingreditents,cooking_time,cooking_instructions)

user = cooking()

print("Displaying recipe .....")
print(f"Name: {user.recipe_name},\n Ingreditents: {user.ingreditents},\nCooking Time:{user.cooking_time},\ninstructions:{user.cooking_instructions}")

    