import reading_files
import functions_plots
import numpy as np
from fpdf import FPDF
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    p = '/work/bb1005/b381361/'
    p_modis = p + 'echam_postproc/aerosol_data_comparison/AOD_satellite_all_products/data/MODIS_ncfiles/'
    p_model = p + 'my_experiments/'
    exp = ['echam_base','ac3_arctic','ac3_arctic_nomask']
    list_ex = []




    da_modis = reading_files.read_modis_aqua(p_modis)
    for ex in exp:
        print('\n'+ex)
        pdf = FPDF('P', 'mm', 'A4')
        pdf.add_page()
        pdf.set_font('arial', 'B', 13.0)
        pdf.cell(40, 10, align='L', txt=ex, ln=True)
        pdf.cell(40, 10, align='L', txt='Mean annual AOD 550nm (2010) ', ln=True)
        reading_files.read_all_annual_diff(p_model, p_modis, ex, pdf)

        da_model_ds,da_model_dr = reading_files.read_model(p_model,ex)
        # diff = da_model_int - da_modis[i]
        pdf.cell(40, 30, align='L', txt='Seasonal mean AOD 550nm (2010) \n', ln=True)
        reading_files.define_region(da_model_dr,
                                    da_model_dr[0].lat,
                                    da_model_dr[0].lon % 360,
                                    f'2010 model ',
                                    pdf,
                                    quarters=True)
        pdf.cell(ln=0, h=5.0, align='L', w=0, txt='\n', border = 0)


        #convert echam grid into modis grid
        # for i in range(len(da_model_dr)):
        #     da_model_int = da_model_dr[i]#reading_files.regrid(da_modis[i], da_model_ds[i], da_model_dr[i])
        #     diff = da_model_int - da_modis[i]

        #     mean_diff = np.round(diff.mean(skipna=True),2)
        #     std_diff = np.round(float(np.nanstd(diff, ddof=1)),3) # model data's standard deviation at station location
        #     print('mean month difference ', i+1, mean_diff,'+-', std_diff)

        list_ex.append(da_model_dr)
        pdf.output('plots/mean_std_values'+ex + '.pdf', 'F')

    print('done')

    #plotting difference between model experiments
    for i,da in enumerate(list_ex[0]):
        mo_diff = list_ex[1][i] - da
        functions_plots.plot_diff(mo_diff.lon,
                                   mo_diff.lat,
                                   mo_diff,
                                   'Mean difference AOD 550nm \n (echam_base - ac3_arctic) month: ' + str(i+1),
                                   -0.1,
                                   0.1)

    diff_mean = (sum(list_ex[1])/len(list_ex[0])
                 - sum(list_ex[0])/len(list_ex[0]))
    functions_plots.plot_diff(diff_mean.lon,
                              diff_mean.lat,
                              diff_mean,
                              'Annual Mean difference AOD 550nm \n (echam_base - ac3_arctic) 2010',
                              -0.02,
                              0.02)

    diff_mean = (sum(list_ex[2])/len(list_ex[0])
                 - sum(list_ex[0])/len(list_ex[0]))
    functions_plots.plot_diff(diff_mean.lon,
                              diff_mean.lat,
                              diff_mean,
                              'Annual Mean difference AOD 550nm \n (echam_base - ac3_arctic_nomask) 2010',
                              -0.02,
                              0.02)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/