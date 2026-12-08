from recipe_manager import RecipeManager


manager = RecipeManager()


def get_ingredients():
    ingredients = []

    print("\nEnter Ingredients")
    print("Type 'done' as ingredient name to finish.")

    while True:
        name = input("\nIngredient Name: ").strip()

        if name.lower() == "done":
            break

        if not name:
            print("Ingredient name cannot be empty.")
            continue

        quantity = input("Quantity: ")
        unit = input("Unit (grams, cups, pieces, ml, etc.): ")

        ingredients.append({
            "name": name,
            "quantity": quantity,
            "unit": unit
        })

    return ingredients


def display_recipes(recipes):
    if not recipes:
        print("\nNo recipes found.")
        return

    print("\n" + "=" * 75)

    for recipe in recipes:
        favorite = "Yes" if recipe["favorite"] else "No"

        print(f"\nRecipe ID    : {recipe['id']}")
        print(f"Recipe Name  : {recipe['name']}")
        print(f"Category     : {recipe['category']}")
        print(f"Cooking Time : {recipe['cooking_time']} minutes")
        print(f"Servings     : {recipe['servings']}")
        print(f"Favorite     : {favorite}")

        print("\nIngredients:")

        for item in recipe["ingredients"]:
            print(
                f"  - {item['name']}: "
                f"{item['quantity']} {item['unit']}"
            )

        print("\nInstructions:")
        print(recipe["instructions"])

        print("-" * 75)


def add_recipe():
    print("\n========== ADD NEW RECIPE ==========")

    try:
        name = input("Recipe Name: ")
        category = input(
            "Category (Breakfast/Lunch/Dinner/Snacks/"
            "Dessert/Beverages/Other): "
        )

        cooking_time = input("Cooking Time (minutes): ")
        servings = input("Number of Servings: ")

        ingredients = get_ingredients()

        print("\nEnter cooking instructions.")
        instructions = input("Instructions: ")

        recipe = manager.add_recipe(
            name,
            category,
            cooking_time,
            servings,
            ingredients,
            instructions
        )

        print("\nRecipe added successfully!")
        print(f"Recipe ID: {recipe['id']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_recipes():
    display_recipes(manager.get_all_recipes())


def search_recipes():
    keyword = input(
        "\nEnter recipe name or ingredient to search: "
    )

    display_recipes(manager.search_recipes(keyword))


def filter_recipes():
    print("\nCategories:")
    print("Breakfast, Lunch, Dinner, Snacks, Dessert, Beverages, Other")

    category = input("Enter Category: ")

    try:
        display_recipes(manager.filter_by_category(category))
    except ValueError as error:
        print(f"\nError: {error}")


def edit_recipe():
    print("\n========== EDIT RECIPE ==========")

    try:
        recipe_id = int(input("Enter Recipe ID: "))

        if recipe_id <= 0:
            print("Recipe ID must be positive.")
            return

        recipe = manager.get_recipe(recipe_id)

        if recipe is None:
            print("Recipe not found.")
            return

        print("Enter the updated recipe details.")

        name = input(
            f"Recipe Name [{recipe['name']}]: "
        ).strip() or recipe["name"]

        category = input(
            f"Category [{recipe['category']}]: "
        ).strip() or recipe["category"]

        cooking_time = input(
            f"Cooking Time [{recipe['cooking_time']}]: "
        ).strip() or str(recipe["cooking_time"])

        servings = input(
            f"Servings [{recipe['servings']}]: "
        ).strip() or str(recipe["servings"])

        print("\nCurrent ingredients:")
        for item in recipe["ingredients"]:
            print(
                f"{item['name']}: {item['quantity']} {item['unit']}"
            )

        replace = input(
            "\nReplace ingredients? (y/n): "
        ).strip().lower()

        if replace == "y":
            ingredients = get_ingredients()
        else:
            ingredients = recipe["ingredients"]

        instructions = input(
            "New Instructions (press Enter to keep existing): "
        ).strip() or recipe["instructions"]

        manager.update_recipe(
            recipe_id,
            name,
            category,
            cooking_time,
            servings,
            ingredients,
            instructions
        )

        print("\nRecipe updated successfully!")

    except ValueError as error:
        print(f"\nError: {error}")


def delete_recipe():
    print("\n========== DELETE RECIPE ==========")

    try:
        recipe_id = int(input("Enter Recipe ID: "))

        if recipe_id <= 0:
            print("Recipe ID must be positive.")
            return

        recipe = manager.get_recipe(recipe_id)

        if recipe is None:
            print("Recipe not found.")
            return

        confirmation = input(
            f"Delete '{recipe['name']}'? (y/n): "
        ).strip().lower()

        if confirmation == "y":
            manager.delete_recipe(recipe_id)
            print("Recipe deleted successfully.")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Enter a valid recipe ID.")


def toggle_favorite():
    try:
        recipe_id = int(input("\nEnter Recipe ID: "))

        if recipe_id <= 0:
            print("Recipe ID must be positive.")
            return

        recipe = manager.toggle_favorite(recipe_id)

        if recipe is None:
            print("Recipe not found.")
        else:
            print(
                f"Favorite status updated: {recipe['favorite']}"
            )

    except ValueError:
        print("Enter a valid recipe ID.")


def view_favorites():
    display_recipes(manager.get_favorites())


def create_shopping_list():
    print("\n========== CREATE SHOPPING LIST ==========")

    try:
        raw_ids = input(
            "Enter Recipe IDs separated by commas: "
        )

        recipe_ids = [
            int(item.strip())
            for item in raw_ids.split(",")
            if item.strip()
        ]

        if not recipe_ids or any(item <= 0 for item in recipe_ids):
            print("Enter at least one valid positive Recipe ID.")
            return

        if len(recipe_ids) != len(set(recipe_ids)):
            print("Duplicate Recipe IDs are not allowed.")
            return

        shopping_list = manager.generate_shopping_list(recipe_ids)

        print("\n========== SHOPPING LIST ==========")

        for index, item in enumerate(shopping_list, start=1):
            print(
                f"{index}. {item['name']} - "
                f"{item['quantity']:g} {item['unit']}"
            )

        print("===================================")

    except ValueError as error:
        print(f"\nError: {error}")


def show_report():
    report = manager.get_report()

    print("\n========== COOKBOOK REPORT ==========")

    print(f"Total Recipes       : {report['total_recipes']}")
    print(f"Favorite Recipes    : {report['favorite_recipes']}")
    print(
        f"Total Cooking Time : "
        f"{report['total_cooking_time']} minutes"
    )

    print("\nCategory Summary:")

    if not report["category_counts"]:
        print("No recipe records available.")

    for category, count in report["category_counts"].items():
        print(f"{category:<15}: {count}")

    print("=====================================")


def main():
    actions = {
        "1": add_recipe,
        "2": view_recipes,
        "3": search_recipes,
        "4": filter_recipes,
        "5": edit_recipe,
        "6": delete_recipe,
        "7": toggle_favorite,
        "8": view_favorites,
        "9": create_shopping_list,
        "10": show_report
    }

    while True:
        print("\n====================================")
        print("       PERSONAL DIGITAL COOKBOOK")
        print("====================================")
        print("1. Add Recipe")
        print("2. View All Recipes")
        print("3. Search Recipes")
        print("4. Filter by Category")
        print("5. Edit Recipe")
        print("6. Delete Recipe")
        print("7. Add / Remove Favorite")
        print("8. View Favorite Recipes")
        print("9. Generate Shopping List")
        print("10. Cookbook Report")
        print("11. Exit")
        print("====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "11":
            print("\nThank you for using Digital Cookbook Manager!")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("\nInvalid choice. Select 1 to 11.")


if __name__ == "__main__":
    main()
