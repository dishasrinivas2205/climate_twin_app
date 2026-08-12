from fastapi import APIRouter

router = APIRouter(
    prefix="/climate",
    tags=["Climate"]
)


@router.get("/current")
def current_climate():
    return {
        "region": "Karnataka",
        "rainfall_mm": None,
        "max_temperature_c": None,
        "min_temperature_c": None,
        "status": "awaiting_data"
    }