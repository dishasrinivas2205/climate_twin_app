import xarray as xr

from scripts.imd_rainfall import load_imd_rainfall


RAW_FILE = "data/raw/Rainfall_ind2024_rfp25.grd"
OUTPUT_FILE = "data/processed/rainfall_karnataka_2024.nc"


def main():
    print("Loading IMD rainfall data...")

    rainfall = load_imd_rainfall(RAW_FILE)

    print("Cropping Karnataka pilot region...")

    rainfall_karnataka = rainfall.sel(
        longitude=slice(74.0, 78.5),
        latitude=slice(11.5, 18.5),
    )

    print("Identifying valid grid cells...")

    valid_cells = rainfall_karnataka.count(dim="time") > 0

    rainfall_karnataka = rainfall_karnataka.where(
        valid_cells
    )

    print("Saving processed dataset...")

    rainfall_karnataka.to_netcdf(OUTPUT_FILE)

    print(f"Saved: {OUTPUT_FILE}")
    print(f"Shape: {rainfall_karnataka.shape}")


if __name__ == "__main__":
    main()