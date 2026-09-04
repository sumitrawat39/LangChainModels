from langchain_core.tools import tool
import requests
from langchain_core.tools import InjectedToolArg
from typing import Annotated

@tool
def get_conversion_factor(base_currency: str, target_currency: str) -> float:
    """
    Fetches the currency conversion factor between a base currency
    and a target currency.
    """

    url = f"https://v6.exchangerate-api.com/v6/c754eab14ffab33112e380ca/pair/{base_currency}/{target_currency}"

    response = requests.get(url)

    data = response.json()

    return data["conversion_rate"]


@tool
def convert(base_currency_value: float, conversion_rate: Annotated[float,InjectedToolArg]) -> float:
    """
    Calculates the target currency value using the conversion rate.
    """

    return base_currency_value * conversion_rate


result = convert.invoke({
    "base_currency_value": 100,
    "conversion_rate": 85
})

result1=get_conversion_factor.invoke({'base_currency':'USD','target_currency':'INR'})

print(result)
print(result1)