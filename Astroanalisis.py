import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

##Lectura de datos
file_name = 'dataSummaryInclined.csv'
file_name2 = 'dataSummarySD1500.csv'
data = pd.read_csv(file_name2, delimiter=',', header=0, names=['id','sdid','gpstime','sd1500','multiEye','sd_gpsnanotime','sd_theta','sd_dtheta','sd_phi','sd_dphi','sd_energy','sd_denergy','sd_l','sd_b','sd_ra','sd_dec','sd_x','sd_dx','sd_y','sd_dy','sd_z','sd_easting','sd_northing','sd_altitude','sd_R','sd_dR','sd_s1000','sd_ds1000','sd_s38','sd_gcorr','sd_wcorr','sd_beta','sd_gamma','sd_chi2','sd_ndf','sd_geochi2','sd_geondf','sd_nbstat','fd_id','fd_gpsnanotime','fd_hdSpectrumEye','fd_hdCalibEye','fd_hdXmaxEye','fd_theta','fd_dtheta','fd_phi','fd_dphi','fd_l','fd_b','fd_ra','fd_dec','fd_totalEnergy','fd_dtotalEnergy','fd_calEnergy','fd_dcalEnergy','fd_xmax','fd_dxmax','fd_heightXmax','fd_distXmax','fd_dEdXmax','fd_ddEdXmax','fd_x','fd_dx','fd_y','fd_dy','fd_z','fd_easting','fd_northing','fd_altitude','fd_cherenkovFraction','fd_minViewAngle','fd_uspL','fd_duspL','fd_uspR','fd_duspR','fd_hottestStationId','fd_distSdpStation','fd_distAxisStation','sd_exposure'])

##Cálculo de ángulos
cenital_angle=np.nanmedian(data.sd_theta)
dcenital_angle=np.nanmedian(data.sd_dtheta)
print("El ángulo cenital es: ",cenital_angle)
print("La desviación estándar del ángulo cenital es: ",dcenital_angle)
acimuthal_angle=np.nanmedian(data.sd_phi)
dacimuthal_angle=np.nanmedian(data.sd_dphi)
print("El ángulo acimutal es: ",acimuthal_angle)
print("La desviación estándar del ángulo acimutal es: ",dacimuthal_angle)

print('\n')

#Conteo de eventos con energía mayor a 50 EeV
Energy_count_sd=0
for i in data.sd_energy:
    if(i>50):
        Energy_count_sd+=1
print("Cantidad de eventos con energía mayor a 50 EeV en sd: ",Energy_count_sd)

Energy_count_fd=0
for i in data.fd_totalEnergy:
    if(i>50):
        Energy_count_fd+=1
print("Cantidad de eventos con energía mayor a 50 EeV en fd: ",Energy_count_fd)

print('\n')

#Cálculo de energías máximas y mínimas
max_energy_sd=np.nanmax(data.sd_energy)
dmax_energy_sd=data.sd_denergy[data.sd_energy.idxmax()]
print("La energía máxima registrada en sd es: ",max_energy_sd)
print("La desviación estándar de la energía máxima en sd es: ",dmax_energy_sd)
max_energy_fd=np.nanmax(data.fd_totalEnergy)
dmax_energy_fd=data.fd_dtotalEnergy[data.fd_totalEnergy.idxmax()]
print("La energía máxima registrada en fd es: ",max_energy_fd)
print("La desviación estándar de la energía máxima en fd es: ",dmax_energy_fd)

print('\n')

min_energy_sd=np.nanmin(data.sd_energy)
dmin_energy_sd=data.sd_denergy[data.sd_energy.idxmin()]
print("La energía mínima registrada en sd es: ",min_energy_sd)
print("La desviación estándar de la energía mínima en sd es: ",dmin_energy_sd)
min_energy_fd=np.nanmin(data.fd_totalEnergy)
dmin_energy_fd=data.fd_dtotalEnergy[data.fd_totalEnergy.idxmin()]
print("La energía mínima registrada en fd es: ",min_energy_fd)
print("La desviación estándar de la energía mínima en fd es: ",dmin_energy_fd)


#Logaritmo de la energía
log_energy_fd=np.log10(data.fd_totalEnergy*1e18)
log_energy_fd=log_energy_fd.values
fd_xmax=data.fd_xmax.values




#Creamos diccionarios que organicen los datos por intervalos de energía
energy={'19.4':[], '19.2':[], '19.0':[], '18.9':[], '18.8':[], '18.7':[], '18.6':[], '18.5':[], '18.4':[], '18.3':[], '18.2':[], '18.1':[], '18.0':[]}
xmax={'19.4':[], '19.2':[], '19.0':[], '18.9':[], '18.8':[], '18.7':[], '18.6':[], '18.5':[], '18.4':[], '18.3':[], '18.2':[], '18.1':[], '18.0':[]}

#Ordenamos los datos
for i in range(len(log_energy_fd)):
    if log_energy_fd[i] > 19.4:
        energy['19.4'].append(log_energy_fd[i])
        xmax['19.4'].append(fd_xmax[i])
    elif log_energy_fd[i] > 19.2:
        energy['19.2'].append(log_energy_fd[i])
        xmax['19.2'].append(fd_xmax[i])
    elif log_energy_fd[i] > 19.0:
        energy['19.0'].append(log_energy_fd[i])
        xmax['19.0'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.9:
        energy['18.9'].append(log_energy_fd[i])
        xmax['18.9'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.8:
        energy['18.8'].append(log_energy_fd[i])
        xmax['18.8'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.7:
        energy['18.7'].append(log_energy_fd[i])
        xmax['18.7'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.6:
        energy['18.6'].append(log_energy_fd[i])
        xmax['18.6'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.5:
        energy['18.5'].append(log_energy_fd[i])
        xmax['18.5'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.4:
        energy['18.4'].append(log_energy_fd[i])
        xmax['18.4'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.3:
        energy['18.3'].append(log_energy_fd[i])
        xmax['18.3'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.2:
        energy['18.2'].append(log_energy_fd[i])
        xmax['18.2'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.1:
        energy['18.1'].append(log_energy_fd[i])
        xmax['18.1'].append(fd_xmax[i])
    elif log_energy_fd[i] > 18.0:
        energy['18.0'].append(log_energy_fd[i])
        xmax['18.0'].append(fd_xmax[i])

mediaX=[]
stdX=[]
mediaE=[]
stdE=[]

#Calculamos la media y desviación estándar de Xmax para cada intervalo de energía
for x in xmax.keys():
    mediaX.append(np.nanmean(xmax[x]))
    stdX.append(np.nanstd(xmax[x]))

for energia in energy.keys():
    mediaE.append(np.nanmean(energy[energia]))
    stdE.append(np.nanstd(energy[energia]))



#Realizamos los plots

fig=plt.figure(figsize=[16,14])
ax=fig.gca()
plt.plot(mediaE, mediaX, 'b.', markersize=14)
plt.errorbar(mediaE, mediaX, yerr=stdX, xerr=stdE, fmt='o', capsize=5, label="$Datos (\pm \sigma)$")

# Agregamos las líneas de los modelos EPOS-LHC para protón e hierro
x_modelos = np.linspace(18, 19.75, 100)
xmax_proton = 60.5 * (x_modelos - 18) + 765
xmax_iron = 58.0 * (x_modelos - 18) + 670


plt.plot(x_modelos, xmax_proton, color='red', linestyle='--', label='EPOS-LHC: Protón')
plt.plot(x_modelos, xmax_iron, color='blue', linestyle='--', label='EPOS-LHC: Hierro')

plt.xlabel(r'$log_{10}(E)$',fontsize=25)
plt.ylabel(r'$X_{max}$ [g/cm$^2$]',fontsize=25)

plt.legend(loc='best',fontsize=25)

for axis in ['top','bottom','left','right']:
    ax.spines[axis].set_linewidth(1.5)
plt.tick_params(axis="x", labelsize=25, labelrotation=0, labelcolor="black")
plt.tick_params(axis="y", labelsize=25, labelrotation=0, labelcolor="black")
plt.grid()

plt.show()

# Guardamos los datos en un archivo de texto
with open(f'Tabla_datos.txt', 'w') as archivo:
        archivo.write('E \t stdE \t Xmax \t stdXmax \n')
        for i in range(len(mediaE)):
            archivo.write(f'{mediaE[i]:.4f} \t {stdE[i]:.4f} \t {mediaX[i]:.2f} \t {stdX[i]:.2f} \n')



#Realizamos el histograma de Xmax entre las energías 18.0 y 18.5
xvalues=[]
xvalues.extend(xmax['18.0'])
xvalues.extend(xmax['18.1'])
xvalues.extend(xmax['18.2'])
xvalues.extend(xmax['18.3'])
xvalues.extend(xmax['18.4'])


Evalues=[]
Evalues.extend(energy['18.0'])
Evalues.extend(energy['18.1'])
Evalues.extend(energy['18.2'])
Evalues.extend(energy['18.3'])
Evalues.extend(energy['18.4'])


x_data = [val for val in xvalues if not np.isnan(val)]

# Definimos la función exponencial para el ajuste
def funcion_exp(x, a, b):
    return np.exp(a + b * x)

#Crear el histograma y obtener los datos de los bines
counts, bin_edges, _ = plt.hist(x_data, bins=30, range=(600, 1100), 
                                color='skyblue', edgecolor='black', alpha=0.7, label='Datos')

# Calculamos el centro de cada bin (eje X para el ajuste)
bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

# Filtrarmos los datos para el rango de ajuste [750, 1000]
mask = (bin_centers >= 750) & (bin_centers <= 1000) & (counts > 0)
x_fit = bin_centers[mask]
y_fit = counts[mask]

# Realizamos ajuste exponencial a la cola del histograma
popt, pcov = curve_fit(funcion_exp, x_fit, y_fit, p0=[10, -0.01])

# Extraer los errores estándar de los parámetros
perr = np.sqrt(np.diag(pcov))
error_a = perr[0]
error_b = perr[1]

# Calcular Lambda (1/b) y su error usando propagación de errores
lambda_val = -1 / popt[1]
error_lambda = abs(error_b / (popt[1]**2))



# Generar puntos para dibujar la línea del ajuste
x_linea = np.linspace(750, 1000, 100)
y_linea = funcion_exp(x_linea, *popt)

# Plotear la línea de ajuste
plt.plot(x_linea, y_linea, color='red', lw=3, 
         label=f'Ajuste: $1/b = {lambda_val:.2f} \pm {error_lambda:.2f}$')


plt.axvspan(750, 1000, color='gray', alpha=0.1, label='Rango de ajuste')
plt.xlabel(r'$X_{max}$ [g/cm$^2$]', fontsize=14)
plt.ylabel('Número de eventos', fontsize=14)

plt.legend()
plt.grid(alpha=0.3)
plt.show()

# Imprimir los resultados del ajuste
print(f"Parámetro a: {popt[0]:.4f} ± {error_a:.4f}")
print(f"Parámetro b: {popt[1]:.6f} ± {error_b:.6f}")
print(f"Lambda (inversa): {lambda_val:.2f} ± {error_lambda:.2f} g/cm^2")