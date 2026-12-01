import xarray as xr
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Setup custom function paths
functions_path = Path("/home/mokr/Loss_Functions_Paper/ML_Functions/")
sys.path.append(str(functions_path))

from ML_Metrics import get_member_summaries_xr

# Define paths
folder = Path('/ec/vol/glofas/reforecasts/4.0/medium-range')
output_file = '/perm/mokr/GloFAS_Summaries.nc'

# Create an empty list to store the individual summary datasets
summary_datasets = []

# Find all matching netcdf files in the directory
# .glob() ensures we actually iterate over files, not the letters in the folder path
nc_files = list(folder.glob('dis_stations_*.nc'))
nc_files.sort() # Optional: sorts chronologically based on filename

print(f"Found {len(nc_files)} files. Processing...")

for file_path in nc_files:
    # Extract the date string from the filename (e.g., 'dis_stations_20190710' -> '20190710')
    # file_path.stem gives the filename without the .nc extension
    date_str = file_path.stem.split('_')[-1] 
    
    # Convert string to a proper pandas datetime object
    init_date = pd.to_datetime(date_str, format='%Y%m%d')
    
    with xr.open_dataset(file_path) as ds:
        # 1. Get the summaries for the current file
        summaries = get_member_summaries_xr(ds['dis']).load()
        
        # 2. Add 'init_date' as a new dimension/coordinate to this dataset
        summaries = summaries.expand_dims(init_date=[init_date])
        
        # 3. Append to our list
        summary_datasets.append(summaries)
        print(f"Processed: {date_str}")

print("Concatenating all dates into a single dataset...")
# Concatenate everything in the list along our newly created 'init_date' dimension
all_summaries = xr.concat(summary_datasets, dim='init_date')

print(f"Saving to {output_file}...")
# xarray uses .to_netcdf() to save files
all_summaries.to_netcdf(output_file)

print("Done!")