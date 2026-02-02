#!/usr/bin/env python
# coding: utf-8

# ## Map with stations location 

# In[2]:


# !conda info
#


# In[1]:


import matplotlib.pyplot as plt
# import matplotlib.colors as mcolors
import cartopy.crs as ccrs
import cartopy as cart
import numpy as np
# import cartopy
# import xarray as xr
import codecs
import pandas as pd
# import matplotlib.cm as cm
# import typhon
# from typhon.plots import cmap2rgba
# 


# In[ ]:


def function_plot_two_pannel(ax, location, names, colors, symbol):
    ax.coastlines(resolution='110m', color='gray')
    ax.set_extent([-100,60,-90,90])

    ind = 0
    for loc, n, c, s in zip(location, names, colors, symbol):
        if len(loc) == 2:
            ax.scatter(x=loc[1], y=loc[0],
                        color=c,
                        label=n,
                        marker=s,
                        transform=ccrs.PlateCarree())
        else:
            ind = 1
            for l in loc:
                ax.scatter(x=l[1], y=l[0],
                            color=c,
                            label=n,
                            marker=s,
                           alpha=1,
                            transform=ccrs.PlateCarree())

    handles, labels = ax.get_legend_handles_labels()
    lgd = dict(zip(labels, handles))
    ax.legend(lgd.values(), lgd.keys(), fontsize=8, loc='lower right')
    gl = ax.gridlines(draw_labels=True,
                      x_inline=False,
                      y_inline=False)  # adding grid lines with labels
    gl.top_labels = False
    gl.right_labels = False
    return ax
    


# In[2]:


file_water = "../observations/SEAWATER_data.csv"


doc = codecs.open(file_water,'r','UTF-8') #open for reading with "universal" type set 'rU'
data_water = pd.read_csv(doc, sep=',')

WAP = data_water[data_water['Event']=='WAP']
NAO = data_water[data_water['Event']=='PASCAL']
CVAO = data_water[data_water['Event']=='CVAO']
PUR12 = data_water[data_water['Event']=='PUR12']
PUR17 = data_water[data_water['Event']=='PUR17']
PUR = pd.concat([PUR12, PUR17])
SB = data_water[data_water['Event']=='SB'] # Stony Brook Harbor (SB), Marina Kuznetsova* and Cindy Lee (FAA)
NWAO = data_water[data_water['Event']=='NAO']   # Marina Kuznetsova et al. 2004 (FAA North Atlantic Ocean)
SATL = data_water[data_water['Event']=='SATL']  # stations (STN) in the subtropical Atlantic (SATL), Reinthaler et al. 2008 (FAA)
WMED = data_water[data_water['Event']=='WMED']     # The western Mediterranean (WMED), Reinthaler et al. 2008 (FAA)
AS98 = data_water[data_water['Event']=='AS98']
BS = data_water[data_water['Event']=='BS']
AS08 = data_water[data_water['Event']=='AS08']

fig, axs = plt.subplots(1,2, figsize=(7, 4),
                       subplot_kw={'projection': ccrs.Robinson()})
axs.flatten()

var_list = [NAO, WAP,CVAO,NWAO,WMED,AS08,PUR12, PUR17,SB,SATL]
loc_list = []
for loc in var_list:
    l_list = [[loc['Latitude'].values[m],loc['Longitude'].values[m]] for m in range(len(loc['Longitude'].values))]
    loc_list.append(l_list)

names = ['NAO','WAP', 'CVAO',
         'NWAO','WMED','AS',
         'PUR12','PUR17',
         'SB','SATL']
cmap = plt.get_cmap('tab20')
symbol = ['o', 'o', '^',
          'o', 'o','o',
          '^','o','o',
          'o']
cmap = plt.colormaps['tab20']
# Take colors at regular intervals spanning the colormap.
colors = cmap(np.linspace(0, 1,11))
function_plot_two_pannel(axs[0],loc_list,names,colors, symbol)


var_list = [NAO, WAP,CVAO]
loc_list = []
for loc in var_list:
    l_list = [[loc['Latitude'].values[m],loc['Longitude'].values[m]] for m in range(len(loc['Longitude'].values))]
    loc_list.append(l_list)
loc_list.append([[78.9175,11.89417]])
loc_list.append([[53.33,-9.9]])

names = ['NAO', 'WAP', 'CVAO', 'SVD', 'MH']#,, 'RS' 'Mace \n Head']
cmap = plt.get_cmap('tab20') #mpl.colormaps['plasma']
colors1 = cmap(np.linspace(0, 1, 4))[-2:]
colors = np.concatenate((colors[:3],colors1))

symbol = ['o', 'o', 'X', 'o', 'D']#,, 'RS' 'Mace \n Head']

function_plot_two_pannel(axs[1],loc_list,names,colors, symbol)
axs[0].set_title(r'$\bf{(a)}$', loc='left')
axs[1].set_title(r'$\bf{(b)}$', loc='left')

plt.tight_layout()
plt.savefig('Observations_sites_water_aer.png', dpi = 300)
plt.show()





