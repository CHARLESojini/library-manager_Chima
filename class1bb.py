def bake_chicken(weight_lbs, seasoning="herbs", stuffed=False):
    """
    Calculate baking time and temperature for chicken.
    
    Parameters:
    - weight_lbs: Weight of the chicken in pounds
    - seasoning: Type of seasoning (default "herbs")
    - stuffed: Whether the chicken is stuffed (default False)
    
    Returns:
    - Dictionary with baking instructions
    """
    # Base temperature
    temp_fahrenheit = 375
    
    # Calculate cooking time (20 minutes per pound)
    base_time = weight_lbs * 20
    
    # Add extra time if stuffed
    if stuffed:
        base_time += 15
    
    # Prepare instructions
    instructions = {
        "temperature": temp_fahrenheit,
        "time_minutes": base_time,
        "seasoning": seasoning,
        "internal_temp": 165,  # Safe internal temperature in Fahrenheit
        "steps": [
            f"1. Preheat oven to {temp_fahrenheit}°F",
            f"2. Season chicken with {seasoning}",
            "3. Place in roasting pan",
            f"4. Bake for {base_time} minutes",
            "5. Check internal temp reaches 165°F",
            "6. Let rest for 10 minutes before carving"
        ]
    }
    
    return instructions

# Example usage
if __name__ == "__main__":
    # Bake a 4-pound chicken with rosemary
    recipe = bake_chicken(4, "rosemary and garlic", False)
    
    print(f"Temperature: {recipe['temperature']}°F")
    print(f"Cooking time: {recipe['time_minutes']} minutes")
    print(f"Seasoning: {recipe['seasoning']}")
    print("\nSteps:")
    for step in recipe['steps']:
        print(step)
