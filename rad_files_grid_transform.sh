base_path='/work/bb1005/b381361'
exp="ac3_arctic"
exp="echam_base"
exp="ac3_arctic_nomask"
modi='echam_postproc/aerosol_data_comparison/AOD_satellite_all_products/data/MODIS_ncfiles'
mofina='annual_g4.timeAvgMap.MYD08_D3_6_1_2010_Aerosol_Optical_Depth_Land_Ocean_Mean.20100131-20101231.180W_90S_180E_90N.nc'
modis=${base_path}/${modi}/${mofina}
list=$(ls -d ${base_path}/my_experiments/${exp}/${exp}*2010*.01_rad.nc)

for i in $list; do

fnm="${i%_*}"
echo $fnm
fnm1=$(echo ${i} | cut -c1-81 )
echo $fnm1
cdo selname,TAU_2D_550nm,geosp,aps,gboxarea $i tmp0.nc
cdo remapcon,${modis} tmp0.nc ${fnm1}_TAU.nc

rm tmp*.nc
done

