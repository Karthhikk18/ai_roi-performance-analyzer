from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.schemes.prediction import PredictionCreate, PredictionOut
from app.services.prediction_service import create_prediction, get_all_predictions

router = APIRouter(prefix="/predictions", tags=["Predictions"])


@router.post("/", response_model=PredictionOut, status_code=201)
def add_prediction(
    data: PredictionCreate,
    db: Session = Depends(get_db),
):
    """Create a prediction and persist its calculated ROI."""
    return create_prediction(db, data)


@router.get("/", response_model=List[PredictionOut])
def list_predictions(db: Session = Depends(get_db)):
    """Return saved predictions, newest first."""
    return get_all_predictions(db)
