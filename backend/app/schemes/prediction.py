from datetime import datetime

from pydantic import BaseModel, ConfigDict


class PredictionCreate(BaseModel):
    model_id: int
    cost: float
    benefit: float


class PredictionOut(PredictionCreate):
    id: int
    roi: float
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
