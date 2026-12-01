import os, sys
import xarray as xr

ensemble = range(11)

out_dir = 'medium-range'

for dir in ['/ec/ws4/tc/emos/work/cems/floods/glofas/emos/glofas_reforecast_4.0/workdir', '/ec/ws4/tc/emos/work/cems/floods/glofas/emos/glofas_reforecast_4.0_2/workdir']:
    items = os.listdir(dir)
    for item in items:
        if os.path.isfile(os.path.join(dir, item)):
            continue
        else:
            path = os.path.join(dir, item, f'EGR{item}00', 'p*', 'results', 'dis_stations.nc')
            # print(path)
            try:
                ds = xr.open_mfdataset(path, concat_dim='ensemble', combine='nested')
                ds = ds.rename({'ObsID': 'station'})
                print(ds)
            except OSError:
                print(f'Could not find {path}')
                continue
            out_path = os.path.join(out_dir, f'dis_stations_{item}.nc')
            ds.to_netcdf(out_path)
            print(f"{out_path} written")
    
