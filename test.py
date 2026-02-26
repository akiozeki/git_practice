import numpy as np
import xarray as xr

dir="/DATA/DATA/PUBLIC_DATA/JRA3Q/NCAR/d640000/anl_p125/2026/202601"
file=f"{dir}/jra3q.anl_p125.0_3_5.hgt-pres-an-ll125.2026010100_2026013118.nc"

var="hgt-pres-an-ll125"

ds=xr.open_dataset(file)

#print(ds)

#print("lon",ds["lon"])
#print("lat",ds["lat"])
#print("plev",ds["pressure_level"])
#print("time",ds["time"])

#print("int_time",ds["utc_date_int"])
#print("str_time",ds["utc_date_str"])
lat=ds["lat"]
hgt=ds[var]
hgt=hgt.sortby("lat")
print(hgt)
#print("var",ds[var])

hgt_500=hgt.sel(pressure_level=500)
#print(hgt_500)

dhdt=hgt_500.differentiate("time")*1e9
#時間はナノセカンドなので単位変換する

a=6370000
rat_cos=1/a*np.cos(lat*np.pi/180)
dhdx=hgt_500.differentiate("lon")*rat_cos
dhdy=hgt_500.differentiate("lat")*rat_cos
#x方向は緯度による重みづけ要


print("dhdt",dhdt)
print("dhdx",dhdx)
print("dhdy",dhdy)
