from scripts.imd_rainfall import load_imd_rainfall


FILE_PATH = "data/raw/Rainfall_ind2024_rfp25.grd"


rainfall = load_imd_rainfall(FILE_PATH)

print("Dataset loaded successfully!")
print()
print("Dimensions:")
print(rainfall.dims)
print()
print("Shape:")
print(rainfall.shape)
print()
print("Coordinates:")
print(rainfall.coords)
print()
print("Dataset:")
print(rainfall)