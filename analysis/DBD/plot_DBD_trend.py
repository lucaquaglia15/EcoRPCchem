import json
import matplotlib.pyplot as plt

def main():

    #Path to files
    #30/09/2026 -> Dry air + glass (2 mm) + single barrier discharge, wrong avg settings on the scope
    #when triggering on "single" -> the average was calculated on the single trigger hence it was the same 
    #as the "pure" channel data
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_air_30_09_single_barrier_glass/"
    #01/10/2026 -> Dry air + glass (2 mm) + single barrier discharge
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_air_01_10_single_barrier_glass/"
    #02/10/2026 -> Dry air + glass (2 mm) + single barrier discharge
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_air_02_10_single_barrier_glass/"
    #15/10/2026 -> Dry air + glass (2 mm) + single barrier discharge -> scan with small voltage steps
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_air_15_10_single_barrier_glass/"
    #20/10/2026 -> Dry Ar + glass (2mm) + single barrier discharge, measurements at different Ar flows and without flow
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_Ar_2_slm_20_10_single_barrier_glass/"
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_Ar_5_slm_20_10_single_barrier_glass/"
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_Ar_10_slm_20_10_single_barrier_glass/"
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_Ar_no_gas_flow_single_barrier_glass/"
    #21/10/2026 -> Dry air + old bakelite (2mm) + single barrier discharge
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_air_21_10_single_barrier_bakelite/"
    #22/10/2026 -> Dry air + old bakelite (2mm) + single barrier discharge + 500 um air gap
    #data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_air_22_10_500um_single_barrier_bakelite/"
    #22/10/2026 -> Dry Ar + old bakelite (2mm) + single barrier discharge + 500 um air gap
    data = "/Users/Luca/marieCurie/EcoRPCchem/data/DBD setup/dry_Ar_5_slm_22_10_500um_single_barrier_bakelite/"

    #Values will be taken from output .json file
    voltages = []
    areas = []
    cap_m1 = [] #first slope
    cap_m2 = [] #second slope
    cap_m3 = [] #third slope
    cap_m4 = [] #fourt slope

    # Opening JSON file
    with open(data+'output.json') as f:
        outputData = json.load(f)

    #key   = string with voltage (+ some other values which will be stripped out)
    #value = dictionary with all the parameter for the given voltage value
    for voltage, parameter in outputData.items():
        #Append voltages
        volt, sep, tail = voltage.partition('-')
        voltages.append(float(str(volt)))

        #Extract other parameters, such as the area, slopes and everything else
        for par,value in parameter.items():
            m1 = value["m1"]
            cap_m1.append(m1)
            m2 = value["m2"]
            cap_m2.append(m2)
            m3 = value["m3"]
            cap_m3.append(m3)
            m4 = value["m4"]
            cap_m4.append(m4)

            #area is in microJ -> divide by 1000 to get mJ
            area = value["area"]
            areas.append(float(area)/1000.)

    #Plot energy vs peak-to-peak voltage
    fig, ax = plt.subplots()
    ax.plot(voltages, areas,"o",color="black",label="Q-V plot area vs voltage")
    ax.set_xlabel('Peak-to-peak voltage [V]')
    ax.set_ylabel('Energy [mJ]')
    ax.grid(linestyle = '--', color = 'lightgrey')

    #Plot slopes vs peak-to-peak voltage
    fig, ax = plt.subplots()
    ax.plot(voltages, cap_m1,"o",color="green",label=r"Slope m1 C$_{cell}$ + C$_{s}$")
    ax.plot(voltages, cap_m2,"o",color="red",label=r"Slope m2 $\zeta _{d}$ + C$_{s}$")
    ax.plot(voltages, cap_m3,"o",color="blue",label=r"Slope m3 C$_{cell}$ + C$_{s}$")
    ax.plot(voltages, cap_m4,"o",color="black",label=r"Slope m4 $\zeta _{d}$ + C$_{s}$")
    ax.set_xlabel('Peak-to-peak voltage [V]')
    ax.set_ylabel('Slopes [F]')
    ax.legend()
    ax.grid(linestyle = '--', color = 'lightgrey')

    plt.show()

if __name__ == "__main__":
    main()