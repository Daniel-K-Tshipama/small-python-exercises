def calculate_grade(marks):
    try:
        if not isinstance(marks, (int, float)) or isinstance(marks, bool):
            raise TypeError
        if marks < 0 or marks > 100:
            raise ValueError
        if marks >= 80:
            return "A"
        elif marks >= 70:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 50:
            return "D"
        else:
            return "F"
    except TypeError as e:
        raise TypeError("Incorrect Datatype") from e
    except ValueError:
        raise ValueError("Invalid range") from None
        
try:
    grade = calculate_grade(49.5)
    assert grade in ("A", "B", "C", "D", "F"), "Unexpected Grade"
except (ValueError, TypeError) as e:
    print(e)
else:
    print(grade)
finally:
    print("Process ended")
