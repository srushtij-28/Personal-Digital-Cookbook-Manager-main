from storage import load_recipes, save_recipes
from validators import (
    validate_text,
    validate_positive_integer,
    validate_category,
    validate_quantity
)


class RecipeManager:

    def __init__(self):
        self.recipes = load_recipes()

    def _next_id(self):
        return max(
            (recipe.get("id", 0) for recipe in self.recipes),
            default=0
        ) + 1

    def _save(self):
        save_recipes(self.recipes)

    def _prepare_ingredients(self, ingredients):
        if not ingredients:
            raise ValueError("Add at least one ingredient.")

        prepared = []

        for ingredient in ingredients:
            name = validate_text(
                ingredient["name"],
                "Ingredient name"
            )

            quantity = validate_quantity(
                ingredient["quantity"]
            )

            unit = validate_text(
                ingredient["unit"],
                "Ingredient unit"
            )

            prepared.append({
                "name": name,
                "quantity": quantity,
                "unit": unit
            })

        return prepared

    def add_recipe(
        self,
        name,
        category,
        cooking_time,
        servings,
        ingredients,
        instructions
    ):
        name = validate_text(name, "Recipe name")
        category = validate_category(category)

        cooking_time = validate_positive_integer(
            cooking_time,
            "Cooking time"
        )

        servings = validate_positive_integer(
            servings,
            "Servings"
        )

        instructions = validate_text(
            instructions,
            "Cooking instructions"
        )

        ingredients = self._prepare_ingredients(ingredients)

        recipe = {
            "id": self._next_id(),
            "name": name,
            "category": category,
            "cooking_time": cooking_time,
            "servings": servings,
            "ingredients": ingredients,
            "instructions": instructions,
            "favorite": False
        }

        self.recipes.append(recipe)
        self._save()

        return recipe

    def get_all_recipes(self):
        return sorted(
            self.recipes,
            key=lambda recipe: recipe["name"].lower()
        )

    def get_recipe(self, recipe_id):
        return next(
            (
                recipe for recipe in self.recipes
                if recipe["id"] == recipe_id
            ),
            None
        )

    def update_recipe(
        self,
        recipe_id,
        name,
        category,
        cooking_time,
        servings,
        ingredients,
        instructions
    ):
        recipe = self.get_recipe(recipe_id)

        if recipe is None:
            return None

        name = validate_text(name, "Recipe name")
        category = validate_category(category)

        cooking_time = validate_positive_integer(
            cooking_time,
            "Cooking time"
        )

        servings = validate_positive_integer(
            servings,
            "Servings"
        )

        instructions = validate_text(
            instructions,
            "Cooking instructions"
        )

        ingredients = self._prepare_ingredients(ingredients)

        recipe.update({
            "name": name,
            "category": category,
            "cooking_time": cooking_time,
            "servings": servings,
            "ingredients": ingredients,
            "instructions": instructions
        })

        self._save()
        return recipe

    def delete_recipe(self, recipe_id):
        recipe = self.get_recipe(recipe_id)

        if recipe is None:
            return False

        self.recipes.remove(recipe)
        self._save()

        return True

    def search_recipes(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        results = []

        for recipe in self.recipes:
            name_match = keyword in recipe["name"].lower()

            ingredient_match = any(
                keyword in item["name"].lower()
                for item in recipe["ingredients"]
            )

            if name_match or ingredient_match:
                results.append(recipe)

        return results

    def filter_by_category(self, category):
        category = validate_category(category)

        return [
            recipe for recipe in self.recipes
            if recipe["category"] == category
        ]

    def get_favorites(self):
        return [
            recipe for recipe in self.recipes
            if recipe["favorite"]
        ]

    def toggle_favorite(self, recipe_id):
        recipe = self.get_recipe(recipe_id)

        if recipe is None:
            return None

        recipe["favorite"] = not recipe["favorite"]
        self._save()

        return recipe

    def generate_shopping_list(self, recipe_ids):
        shopping_list = {}

        for recipe_id in recipe_ids:
            recipe = self.get_recipe(recipe_id)

            if recipe is None:
                raise ValueError(
                    f"Recipe ID {recipe_id} does not exist."
                )

            for ingredient in recipe["ingredients"]:
                key = (
                    ingredient["name"].strip().lower(),
                    ingredient["unit"].strip().lower()
                )

                if key not in shopping_list:
                    shopping_list[key] = {
                        "name": ingredient["name"],
                        "quantity": 0,
                        "unit": ingredient["unit"]
                    }

                shopping_list[key]["quantity"] += ingredient["quantity"]

        return sorted(
            shopping_list.values(),
            key=lambda item: item["name"].lower()
        )

    def get_report(self):
        category_counts = {}

        for recipe in self.recipes:
            category = recipe["category"]

            category_counts[category] = (
                category_counts.get(category, 0) + 1
            )

        total_cooking_time = sum(
            recipe["cooking_time"]
            for recipe in self.recipes
        )

        return {
            "total_recipes": len(self.recipes),
            "favorite_recipes": len(self.get_favorites()),
            "total_cooking_time": total_cooking_time,
            "category_counts": category_counts
        }
