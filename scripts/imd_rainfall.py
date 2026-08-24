from pathlib import Path

import numpy as np
import xarray as xr


# IMD 0.25° rainfall grid
N_DAYS = 366
N_LONGITUDE = 135
N_LATITUDE = 129

START_LONGITUDE = 66.5
START_LATITUDE = 6.5
GRID_SPACING = 0.25


def load_imd_rainfall(file_path: str | Path) -> xr.DataArray:
    """
    Load an IMD 0.25° gridded rainfall .GRD file.

    Returns
    -------
    xr.DataArray
        Rainfall with dimensions:
        (time, longitude, latitude)
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Rainfall file not found: {file_path}")

    expected_values = N_DAYS * N_LONGITUDE * N_LATITUDE

    data = np.fromfile(
        file_path,
        dtype=np.float32,
    )

    if data.size != expected_values:
        raise ValueError(
            f"Unexpected number of values: {data.size}. "
            f"Expected {expected_values}."
        )

    data = data.reshape(
    N_DAYS,
    N_LONGITUDE,
    N_LATITUDE,
)

    data[data == -999.0] = np.nan

    longitude = (
        START_LONGITUDE
        + np.arange(N_LONGITUDE) * GRID_SPACING
    )

    latitude = (
        START_LATITUDE
        + np.arange(N_LATITUDE) * GRID_SPACING
    )

    time = np.arange(
        np.datetime64("2024-01-01"),
        np.datetime64("2025-01-01"),
        dtype="datetime64[D]",
    )

    rainfall = xr.DataArray(
        data,
        coords={
            "time": time,
            "longitude": longitude,
            "latitude": latitude,
        },
        dims=[
            "time",
            "longitude",
            "latitude",
        ],
        name="rainfall",
        attrs={
            "units": "mm",
            "source": "India Meteorological Department",
            "grid_resolution": "0.25 degree",
        },
    )

    return rainfall