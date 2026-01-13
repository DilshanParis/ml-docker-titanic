# Model loading and prediction

from pydantic import BaseModel

class TitanicInput(BaseModel):
    Pclass: int
    Sex: str
    Age: float
    Fare: float
    Embarked: str
