from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    data: list[str]

FULL_NAME = "paavas_goyal"
DOB = "24062004"
EMAIL = "paavassss@gmail.com"
ROLL_NO = "22BHI10078"

USER_ID = f"{FULL_NAME}_{DOB}"

def alternating_caps(s: str) -> str:
    result, upper = "", True
    for ch in s[::-1]:
        if ch.isalpha():
            result += ch.upper() if upper else ch.lower()
            upper = not upper
    return result

@app.post("/bfhl")
def process_data(input_data: InputData):
    evens, odds, alphabets, specials = [], [], [], []
    total = 0

    for item in input_data.data:
        if item.isdigit():
            num = int(item)
            if num % 2 == 0:
                evens.append(item)
            else:
                odds.append(item)
            total += num
        elif item.isalpha():
            alphabets.append(item.upper())
        else:
            specials.append(item)

    concat_str = alternating_caps("".join([ch for ch in input_data.data if ch.isalpha()]))

    return {
        "is_success": True,
        "user_id": USER_ID,
        "email": EMAIL,
        "roll_number": ROLL_NO,
        "odd_numbers": odds,
        "even_numbers": evens,
        "alphabets": alphabets,
        "special_characters": specials,
        "sum": str(total),
        "concat_string": concat_str
    }
