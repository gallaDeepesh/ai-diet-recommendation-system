import pandas as pd
from langchain.tools import tool

nutrition_df = pd.read_csv("nutrition_data.csv")

@tool
def calculate_bmi(weight_kg: float, height_cm: float) -> str:
    """
    Calculates BMI and returns the category.
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
    """
    height_m = height_cm / 100
    bmi = round(weight_kg / (height_m ** 2), 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return f"BMI: {bmi} | Category: {category}"


@tool
def calculate_daily_calories(
    weight_kg: float,
    height_cm: float,
    age: int,
    gender: str,
    activity_level: str,
    goal: str
) -> str:
    """
    Calculates daily calorie requirement using Harris-Benedict equation.
    Args:
        weight_kg: Weight in kg
        height_cm: Height in cm
        age: Age in years
        gender: 'male' or 'female'
        activity_level: 'sedentary', 'light', 'moderate', 'active', 'very_active'
        goal: 'weight_loss', 'maintain', 'weight_gain'
    """
    # BMR calculation
    if gender.lower() == "male":
        bmr = 88.362 + (13.397 * weight_kg) + (4.799 * height_cm) - (5.677 * age)
    else:
        bmr = 447.593 + (9.247 * weight_kg) + (3.098 * height_cm) - (4.330 * age)

    # Activity multiplier
    activity_factors = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very_active": 1.9
    }
    factor = activity_factors.get(activity_level.lower(), 1.55)
    tdee = round(bmr * factor)

    # Adjust for goal
    if goal.lower() == "weight_loss":
        target = tdee - 500
    elif goal.lower() == "weight_gain":
        target = tdee + 300
    else:
        target = tdee

    return (
        f"BMR: {round(bmr)} kcal | "
        f"TDEE: {tdee} kcal | "
        f"Target daily calories ({goal}): {target} kcal"
    )


@tool
def get_nutrition_data(
    category: str,
    diet_preference: str,
    max_items: int = 5
) -> str:
    """
    Retrieves nutrition data filtered by meal category and diet preference.
    Args:
        category: 'breakfast', 'lunch', 'dinner', or 'snack'
        diet_preference: 'vegetarian', 'non_vegetarian', or 'vegan'
        max_items: number of food items to return (default 5)
    """
    non_veg_foods = {"Grilled Chicken", "Salmon", "Boiled Eggs"}
    vegan_exclude = non_veg_foods | {"Milk (low-fat)", "Greek Yogurt", "Paneer"}

    filtered = nutrition_df[nutrition_df["category"] == category.lower()].copy()

    if diet_preference.lower() == "vegetarian":
        filtered = filtered[~filtered["food_name"].isin(non_veg_foods)]
    elif diet_preference.lower() == "vegan":
        filtered = filtered[~filtered["food_name"].isin(vegan_exclude)]

    items = filtered.head(max_items)
    result = []
    for _, row in items.iterrows():
        result.append(
            f"{row['food_name']}: {row['calories']} kcal, "
            f"P:{row['protein']}g, C:{row['carbs']}g, F:{row['fat']}g"
        )

    return f"Foods for {category} ({diet_preference}):\n" + "\n".join(result)