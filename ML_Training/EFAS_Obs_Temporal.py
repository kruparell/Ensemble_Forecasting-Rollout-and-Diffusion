import xarray as xr
import pandas as pd
import numpy as np
from pathlib import Path
import sys

functions_path = Path("/home/mokr/Loss_Functions_Paper/ML_Functions/")
sys.path.append(str(functions_path))
from ML_Metrics import get_obs_summaries_dis  # fix: import the right function

folder = Path('/ec/vol/water/cems_qts_obs/qobs_daily/nc')
output_file = '/perm/mokr/EFAS_Obs_Summaries.nc'


# Filter the dataframe to only rows where Calibration_ID is in station_ids
ds_summaries = xr.open_dataset('/perm/mokr/GloFAS_Summaries.nc')
station_ids = ds_summaries['station'].values

Metadata = pd.read_csv('/perm/ecm3644/Caravane_Mapping/1arcmin_Cama_Mapping/Efas-Glofas-1-arcmin-cama/Second-round-mapping-Final/Hydro_Metadata/Hydro_Metadata.csv')
Glofas_Metadata = Metadata[Metadata['GloFAS'] == 1]
filtered_Glofas = Glofas_Metadata[['EFAS_ID', 'Calibration_ID']].loc[
    Glofas_Metadata['Calibration_ID'].isin(station_ids)
]

valid_stations = filtered_Glofas['EFAS_ID'].values
print(len(valid_stations))

summary_datasets = []
nc_files = sorted(folder.glob('Qobs_24_*.nc'))
# nc_files = nc_files[0:2]
print(f"Found {len(nc_files)} files. Processing...")

for file_path in nc_files:
    with xr.open_dataset(file_path) as ds:
        ds = ds.sel(station=ds['station'].isin(valid_stations))
        summaries = get_obs_summaries_dis(ds).load()  # shape: (time, station)

        summary_datasets.append(summaries)

print("Concatenating...")
all_summaries = xr.concat(summary_datasets, dim='init_date')
# Final shape: (init_date=~50*365, station=N)

print(f"Saving to {output_file}...")
all_summaries.to_netcdf(output_file)
print("Done!")