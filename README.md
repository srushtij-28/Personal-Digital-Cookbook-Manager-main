
# Personal Digital Cookbook Manager

A Python-based application for organizing recipes, managing ingredients, storing cooking instructions, and generating shopping lists.

## Features

- Add, edit, view, and delete recipes.
- Organize recipes by category.
- Store ingredients and quantities.
- Maintain cooking instructions.
- Search recipes by name or ingredient.
- Mark favorite recipes.
- Generate combined shopping lists.
- View recipe statistics.
- Store recipe information in JSON.

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling
- Exception Handling

## Project Structure

Digital_Cookbook_Manager/
├── main.py
├── recipe_manager.py
├── storage.py
├── validators.py
├── data/
│   └── recipes.json
├── requirements.txt
├── .gitignore
└── README.md

## Installation

1. Install Python 3.10 or above.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Run the application:

   python main.py

No external packages are required.

## Recipe Categories

- Breakfast
- Lunch
- Dinner
- Snacks
- Dessert
- Beverages
- Other

## How to Use

1. Add a new recipe.
2. Enter its category, cooking time, and servings.
3. Add ingredients with quantities and units.
4. Enter cooking instructions.
5. Search or filter recipes.
6. Mark frequently used recipes as favorites.
7. Generate a shopping list using multiple recipe IDs.
8. Edit or delete recipes when required.

## Example Recipe

Recipe Name: Vegetable Pulao

Category: Lunch

Cooking Time: 30 minutes

Servings: 2

Ingredients:

- Rice: 1 cup
- Carrot: 1 piece
- Green Peas: 0.5 cup
- Onion: 1 piece
- Oil: 2 tablespoons

Instructions:

1. Wash and soak the rice.
2. Heat oil in a cooking vessel.
3. Add onions and vegetables.
4. Add rice and water.
5. Cook until the rice is ready.

## Data Storage

All recipe information is stored in:

data/recipes.json

The application automatically creates this file when saving recipes.

## Future Improvements

- Add a Tkinter graphical interface.
- Upload recipe images.
- Export recipes to PDF.
- Add weekly meal planning.
- Add calorie and nutrition information.
- Add recipe ratings.
- Add user accounts.

## Author

Python Developer

## License

Created for educational and learning purposes.
