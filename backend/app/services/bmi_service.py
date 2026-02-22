def calculate_bmi(weight: float, height: float) -> tuple[float, str]:
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        classification = "underweight"
    elif bmi < 25:
        classification = "normal weight"
    elif bmi < 30:
        classification = "overweight"
    else:
        classification = "obese"

    return round(bmi, 2), classification
