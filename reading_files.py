import glob
import xarray as xr
import functions_plots
import xesmf as xe
import numpy as np
from fpdf import FPDF


def regrid(ds_modis,ds_in,dr):
    ds_out = xr.Dataset(
        {
            "lat": (["lat"], ds_modis.lat.values,
                    {"units": "degrees_north"}),
            "lon": (["lon"], ds_modis.lon.values,
                    {"units": "degrees_east"}),
        }
    )
    regridder = xe.Regridder(ds_in, ds_out, "conservative")
    dr_out = regridder(dr, keep_attrs=True)
    return dr_out
def read_modis_aqua(path):
    files = glob.glob(path+'g4.timeAvgMap*.nc')
    files.sort()
    aod_modis_months = []
    for i,ff in enumerate(files):
        data = xr.open_dataset(ff)
        lon = data['lon']
        lat = data['lat']
        aod = data['MYD08_D3_6_1_Aerosol_Optical_Depth_Land_Ocean_Mean']
        title = f'MODIS AOD 550nm {i+1}.2010'
        aod_modis_months.append(aod)
        # functions_plots.plot_modis(lon, lat, aod,title)

    return aod_modis_months

def read_model(p, exp):
    p_exp = f'{p}{exp}/'
    files = glob.glob(f'{p_exp}{exp}*2010*TAU.nc')
    files.sort()
    aod_model_months_ds = []
    aod_model_months_dr = []

    for i,ff in enumerate(files):
        data = xr.open_dataset(ff)
        aod_model_months_ds.append(data.mean('time'))

        lon = data['lon']
        lat = data['lat']
        aod = data['TAU_2D_550nm'].mean('time')
        title = f'Model AOD 550nm {i+1}.2010'
        aod_model_months_dr.append(aod)
        # functions_plots.plot_modis(lon, lat, aod,title)

    return aod_model_months_ds,aod_model_months_dr

def mean_std(data , ID , pdf):
    mean_diff = np.round(float(data.mean(skipna=True)), 4)
    std_diff = np.round(float(np.nanstd(data.values)), 5)  # model data's standard deviation at station location
    text =  ID + ' '+ str(mean_diff) + ' +- '+ str(std_diff)
    pdf.cell(40, 10, align='L', txt=text, ln=True)

    print(text)


def find_region(v, cond):
    if len(cond) <= 1:
        v = v.where((cond[0][0] > cond[0][1]) &
                    (cond[0][0] < cond[0][2])
                    , drop=True)
    elif len(cond) > 1:
        v = v.where(((cond[0][0] > cond[0][1]) &
                     (cond[0][0] < cond[0][2]) &
                     (cond[1][0] > cond[1][1]) &
                     (cond[1][0] < cond[1][2]))
                    , drop=True)
    return v


def mean_season_reg(data, m, cond, re_na, tri_na, pdf):
    da_mean = data[m[0]] + data[m[1]] + data[m[2]]
    da_reg = find_region(da_mean / 3, cond)
    name = re_na + ' ' + tri_na
    mean_std(da_reg, name, pdf)
    #     print(da_reg)

def create_dict():

    regions_dict = {'Arctic': [],
                    'Southern Ocean': [],
                    'South Pacific Ocean': [],
                    'North Pacific Ocean': [],
                    'South Atlantic Ocean': [],
                    'North Atlantic Ocean': [],
                    'Indian Ocean': []}
    return regions_dict

def create_dict_quart(regions):
    months = [[11, 0, 1], [2, 3, 4],
              [5, 6, 7], [8, 9, 10]]

    for na in regions.keys():
        regions[na] = {'DJF': [],
                       'MAM': [],
                       'JJA': [],
                       'SON': []}

    return months,regions

def define_region(data, lat, lon, ID, pdf, quarters=False):

    conditions = [[[lat, 60, 90]],
                  [[lat, -90, -60]],
                  [[lat, -60, 0], [lon, 160, 300]],
                  [[lat, 0, 60], [lon, 160, 240]],
                  [[lat, -60, 0], [lon, 300, 360]],
                  [[lat, 0, 60], [lon, 300, 360]],
                  [[lat, -40, 20], [lon, 40, 120]]]

    reg_data_mean = create_dict()
    if quarters:
        tri_months, reg_data_mean = create_dict_quart(reg_data_mean)
        for i, na in enumerate(reg_data_mean.keys()):
            for m, mo in enumerate(reg_data_mean[na].keys()):
                mean_season_reg(data, tri_months[m], conditions[i], na, mo, pdf)
    else:
        for i, na in enumerate(reg_data_mean.keys()):
            reg_data_mean[na] = find_region(data, conditions[i])
            mean_std(reg_data_mean[na], ID + ' '+na, pdf)


def read_all_annual_diff(p_model,p_modis,exp,pdf):
    p_exp = f'{p_model}{exp}/{exp}*2010*TAU.nc'
    print(p_exp)
    # loading all model data
    da_model_ds = xr.open_mfdataset(p_exp,
                                    concat_dim='time',
                                    combine = 'nested').mean('time')
    da_model_dr = da_model_ds['TAU_2D_550nm']


    # Reading MODIS data
    files = glob.glob(p_modis+'annual*nc')
    da_modis = xr.open_dataset(files[0])['MYD08_D3_6_1_Aerosol_Optical_Depth_Land_Ocean_Mean']

    # Calculating difference
    da_model_int = da_model_dr#regrid(da_modis,da_model_ds,da_model_dr)
    diff = da_model_int - da_modis

    # applying land mask to focus on oceanic regions
    # landmask downloaded from
    # (https://psl.noaa.gov/repository/entry/show?entryid=synth%3Ae570c8f9-ec09-4e89-93b4-babd5651e7a9%3AL2NwY3NvaWwvbGFuZG1hc2submM%3D)
    landmask = xr.open_dataset('landmask_modis_grid.nc').isel(time = 0)
    diff = diff.where(landmask['land']!=0.,drop=True)
    functions_plots.plot_diff(diff.lon,
                              diff.lat,
                              diff,
                              'Annual mean difference AOD 550nm \n (Model - MODIS) ' + exp,
                              -0.2,
                              0.2)

    # estimating global mean and std
    mean_std(da_model_int,' global model', pdf)
    mean_std(da_modis,'global MODIS', pdf)
    mean_std(diff,'global difference', pdf)


    yr = '2010'
    lat = da_model_int.lat
    lon = da_model_int.lon % 360
    define_region(da_model_int, lat, lon, ' model', pdf)
    lon = da_modis.lon % 360
    define_region(da_modis, lat, lon, ' MODIS', pdf)
    lon = diff.lon % 360
    define_region(diff, lat, lon, ' difference', pdf)

    # estimating mean and std per regions



