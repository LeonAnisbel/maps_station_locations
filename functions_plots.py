import matplotlib.pyplot as plt
import cartopy.crs as ccrs

def plot_modis(lon,lat,aod,title):
    fig,ax = plt.subplots(1, 1, figsize=(5, 5), subplot_kw={'projection': ccrs.PlateCarree()}, )
    cb = ax.pcolormesh(lon, lat, aod, vmax=0.5, transform=ccrs.PlateCarree())
    fig.colorbar(cb, orientation='horizontal')
    ax.coastlines()
    ax.gridlines(draw_labels=True, )
    ax.set_title(title)
    plt.savefig(f'plots/{title}.png', dpi=300)
    plt.close()

def plot_diff(lon, lat, aod, title, vmi, vma):
    fig,ax = plt.subplots(1, 1, figsize=(5, 5), subplot_kw={'projection': ccrs.PlateCarree()}, )
    cb = ax.pcolormesh(lon, lat, aod,
                       cmap='coolwarm',
                       vmin=vmi,
                       vmax=vma,
                       transform=ccrs.PlateCarree())
    fig.colorbar(cb, orientation='horizontal')
    ax.coastlines()
    ax.gridlines(draw_labels=True, )
    ax.set_title(title)
    plt.savefig(f'plots/{title}.png', dpi=300)
    plt.close()


