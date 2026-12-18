#File to merge all .json outputs from all the spots/areas in a gieven sample and area into a global json file

import json
from pathlib import Path
import os
import pandas as pd
import matplotlib.pyplot as plt

def main():

    p1 = Path("~/marieCurie/EcoRPCchem/data/bakelite/S1/S1_B1/csv_spectra_S1_B1/Area 4 10 kV/Full Area 1_1_cleanSpectrum_df.csv").expanduser() #input file path
    p2 = Path("~/marieCurie/EcoRPCchem/data/bakelite/S1/S1_B3/csv_spectra_S1_B3/Area 6 10 kV/Full Area 1_1_cleanSpectrum_df.csv").expanduser() #input file path

    df_p1 = pd.read_csv(p1, index_col=0)
    df_p2 = pd.read_csv(p2, index_col=0)

    #Broken y axis
    fig, (ax_top, ax_bot) = plt.subplots(
        2,1,
        sharex=True,
        gridspec_kw={
            'height_ratios': [1,3],
            'hspace': 0.05
        }
    )
    
    for ax in (ax_top, ax_bot):
        ax.plot(df_p1.index,df_p1.Counts,color="blue",label="Before exposure")
        ax.plot(df_p2.index,df_p2.Counts,color="red",alpha=0.8,linestyle='--',label="After exposure")
        ax.grid(True,'both',alpha=0.4)

    ax_bot.set_ylim(0,500)
    ax_top.set_ylim(6000,16000)
    ax_top.spines["bottom"].set_visible(False)
    ax_bot.spines["top"].set_visible(False)
    ax_top.tick_params(bottom=False)
    ax_top.tick_params(labelbottom=False)
    
    #Create y axis line break
    d = .5
    kwargs = dict(
        marker=[(-1, -d), (1, d)],
        markersize=12,
        linestyle="none",
        color="k",
        mec="k",
        mew=1,
        clip_on=False,
    )

    ax_top.plot([0, 1], [0, 0], transform=ax_top.transAxes, **kwargs)
    ax_bot.plot([0, 1], [1, 1], transform=ax_bot.transAxes, **kwargs)
    
    #Set labels
    ax_bot.set_xlabel("Energy (keV)")
    ax_bot.set_ylabel("Counts")
    plt.xlim(0,8)
    ax_top.legend()
    #Write element names, hardcoded to make it easier since anyway this is only to show one or two examples
    ax_top.text(0.26, 1.41e+4, "C", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.51, 1e+4, "O", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.7, 400, "Fe", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(1.04, 340, "Na", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(6.4, 80, "Fe", color="black", fontsize=10, ha='center', va='bottom')

    save = True
    if save:
            plt.savefig("../../plots/comparison_S1_B1_S1_B3_beforeAfterExposure.pdf",bbox_inches='tight',dpi=300)

    plt.show()

    #Normalize counts to C. In this simple case C has the most counts before and after so I can just divide by the max counts
    df_p1_copy = df_p1.copy()
    df_p2_copy = df_p2.copy()

    df_p1_copy.Counts = df_p1_copy.Counts/df_p1_copy['Counts'].max()
    df_p2_copy.Counts = df_p2_copy.Counts/df_p2_copy['Counts'].max()

    #Broken y axis
    fig, (ax_top, ax_bot) = plt.subplots(2,1,sharex=True,gridspec_kw={'height_ratios': [1,3],'hspace': 0.05})
        
    for ax in (ax_top, ax_bot):
        ax.plot(df_p1_copy.index,df_p1_copy.Counts,color="blue",label="Before exposure")
        ax.plot(df_p2_copy.index,df_p2_copy.Counts,color="red",alpha=0.8,linestyle='--',label="After exposure")
        ax.grid(True,'both',alpha=0.4)
    
    ax_bot.set_ylim(0,0.12)
    ax_top.set_ylim(0.5,1.3)
    ax_top.spines["bottom"].set_visible(False)
    ax_bot.spines["top"].set_visible(False)
    ax_top.tick_params(bottom=False)
    ax_top.tick_params(labelbottom=False)
        
    #Create y axis line break
    d = .5
    kwargs = dict(
        marker=[(-1, -d), (1, d)],
        markersize=12,
        linestyle="none",
        color="k",
        mec="k",
        mew=1,
        clip_on=False,
    )
    
    ax_top.plot([0, 1], [0, 0], transform=ax_top.transAxes, **kwargs)
    ax_bot.plot([0, 1], [1, 1], transform=ax_bot.transAxes, **kwargs)
    
    #Set labels
    ax_bot.set_xlabel("Energy (keV)")
    ax_bot.set_ylabel("Counts")
    plt.xlim(0,8)
    ax_top.legend()
    #Write element names, hardcoded to make it easier since anyway this is only to show one or two examples
    ax_top.text(0.26, 1.1, "C", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.51, 0.9, "O", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.7, 0.04, "Fe", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(1.04, 0.03, "Na", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(6.4, 0.02, "Fe", color="black", fontsize=10, ha='center', va='bottom')

    save = True
    if save:
            plt.savefig("../../plots/comparison_S1_B1_S1_B3_beforeAfterExposure_normalized.pdf",bbox_inches='tight',dpi=300)


    plt.show()

    #Aged RPC at GIF++ (HV electrode) and virgin bakelite of same production

    p3 = Path("~/marieCurie/EcoRPCchem/data/bakelite/S8/S8_B1/csv_spectra_S8_B1/Area 1 10 kV/Full Area 1_1_cleanSpectrum_df.csv").expanduser() #input file path
    p4 = Path("~/marieCurie/EcoRPCchem/data/bakelite/S6/S6_B6/csv_spectra_S6_B6/Area 2 10 kV/Full Area 1_1_cleanSpectrum_df.csv").expanduser() #input file path

    df_p3 = pd.read_csv(p3, index_col=0)
    df_p4 = pd.read_csv(p4, index_col=0)

    #Broken y axis
    fig, (ax_top, ax_bot) = plt.subplots(
        2,1,
        sharex=True,
        gridspec_kw={
            'height_ratios': [1,2],
            'hspace': 0.05
        }
    )
    
    for ax in (ax_top, ax_bot):
        ax.plot(df_p3.index,df_p3.Counts,color="blue",label="Virgin Bakelite")
        ax.plot(df_p4.index,df_p4.Counts,color="red",alpha=0.8,linestyle='--',label="HV electrode after GIF++ aging")
        ax.grid(True,'both',alpha=0.4)

    ax_bot.set_xlim(0,5)
    ax_top.set_xlim(0,5)
    ax_bot.set_ylim(0,500)
    ax_top.set_ylim(500,12000)
    ax_top.spines["bottom"].set_visible(False)
    ax_bot.spines["top"].set_visible(False)
    ax_top.tick_params(bottom=False)
    ax_top.tick_params(labelbottom=False)
    
    #Create y axis line break
    d = .5
    kwargs = dict(
        marker=[(-1, -d), (1, d)],
        markersize=12,
        linestyle="none",
        color="k",
        mec="k",
        mew=1,
        clip_on=False,
    )

    ax_top.plot([0, 1], [0, 0], transform=ax_top.transAxes, **kwargs)
    ax_bot.plot([0, 1], [1, 1], transform=ax_bot.transAxes, **kwargs)
    
    #Set labels
    ax_bot.set_xlabel("Energy (keV)")
    ax_bot.set_ylabel("Counts")
    plt.xlim(0,4)
    ax_top.legend()
    #Write element names, hardcoded to make it easier since anyway this is only to show one or two examples
    ax_top.text(0.26, 1.05e+4, "C", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.38, 6.5e+3, "N", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.51, 3e+3, "O", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.7, 4e+3, "F", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(1.04, 150, "Na", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(2.3, 400, "S", color="black", fontsize=10, ha='center', va='bottom')

    save = True
    if save:
            plt.savefig("../../plots/comparison_S8_B1_S6_B6_beforeAfterExposure.pdf",bbox_inches='tight',dpi=300)

    plt.show()

    #Same as before but with normalized counts to C. In this case, after the exposure, the counts in F are the highest
    #so I cannot simply get the maximum counts of the spectrum because before it's C and then F so I get the maximum 
    #in the range 0 to 0.5 where the C peak is
    df_p3_copy = df_p3.copy()
    df_p4_copy = df_p4.copy()
    
    subset_p3 = df_p3_copy.loc[0:0.5]
    subset_p4 = df_p4_copy.loc[0:0.5]
    max_index_p3 = subset_p3.iloc[:, 0].idxmax()
    max_p3 = df_p3_copy.loc[max_index_p3].iloc[0] 
    max_index_p4 = subset_p4.iloc[:, 0].idxmax()
    max_p4 = df_p4_copy.loc[max_index_p4].iloc[0] 

    df_p3_copy.Counts = df_p3_copy.Counts/max_p3
    df_p4_copy.Counts = df_p4_copy.Counts/max_p4

    fig, ax = plt.subplots()
    ax.plot(df_p3_copy.index,df_p3_copy.Counts,color="blue",label="Virgin Bakelite")
    ax.plot(df_p4_copy.index,df_p4_copy.Counts,color="red",alpha=0.8,linestyle='--',label="HV electrode after GIF++ aging")
    ax.grid(True,'both',alpha=0.4)
    ax.set_xlabel("Energy (keV)")
    ax.set_ylabel("Counts")
    ax.set_xlim(0,4)
    ax.set_ylim(0,1.2)
    plt.text(0.26, 1.05, "C", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.38, 0.7, "N", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.51, 0.6, "O", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.7, 0.7, "F", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(1.04, 0.015, "Na", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(2.3, 0.15, "S", color="black", fontsize=10, ha='center', va='bottom')

    save = False
    if save:
            plt.savefig("../../plots/comparison_S8_B1_S6_B6_beforeAfterExposure_normalized.pdf",bbox_inches='tight',dpi=300)

    plt.show()
    

    #Aged RPC at GIF++ (HV electrode) and virgin bakelite of same production
    
    p5 = Path("~/marieCurie/EcoRPCchem/data/bakelite/S8/S8_B1/csv_spectra_S8_B1/Area 7 10 kV/Full Area 1_1_cleanSpectrum_df.csv").expanduser() #input file path
    p6 = Path("~/marieCurie/EcoRPCchem/data/bakelite/S6/S6_B6/csv_spectra_S6_B6/Area 3 10 kV/Full Area 1_1_cleanSpectrum_df.csv").expanduser() #input file path

    df_p5 = pd.read_csv(p5, index_col=0)
    df_p6 = pd.read_csv(p6, index_col=0)

    #Broken y axis
    fig, (ax_top, ax_bot) = plt.subplots(
        2,1,
        sharex=True,
        gridspec_kw={
            'height_ratios': [1,2],
            'hspace': 0.05
        }
    )
    
    for ax in (ax_top, ax_bot):
        ax.plot(df_p5.index,df_p5.Counts,color="blue",label="Virgin Bakelite")
        ax.plot(df_p6.index,df_p6.Counts,color="red",alpha=0.8,linestyle='--',label="HV electrode after GIF++ aging")
        ax.grid(True,'both',alpha=0.4)

    ax_bot.set_xlim(0,5)
    ax_top.set_xlim(0,5)
    ax_bot.set_ylim(0,300)
    ax_top.set_ylim(300,12000)
    ax_top.spines["bottom"].set_visible(False)
    ax_bot.spines["top"].set_visible(False)
    ax_top.tick_params(bottom=False)
    ax_top.tick_params(labelbottom=False)
    
    #Create y axis line break
    d = .5
    kwargs = dict(
        marker=[(-1, -d), (1, d)],
        markersize=12,
        linestyle="none",
        color="k",
        mec="k",
        mew=1,
        clip_on=False,
    )

    ax_top.plot([0, 1], [0, 0], transform=ax_top.transAxes, **kwargs)
    ax_bot.plot([0, 1], [1, 1], transform=ax_bot.transAxes, **kwargs)
    
    #Set labels
    ax_bot.set_xlabel("Energy (keV)")
    ax_bot.set_ylabel("Counts")
    plt.xlim(0,4)
    ax_top.legend()
    #Write element names, hardcoded to make it easier since anyway this is only to show one or two examples
    ax_top.text(0.26, 6.5e+3, "C", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.38, 2.5e+3, "N", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.51, 3e+3, "O", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.7, 1.05e+4, "F", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(1.04, 3500, "Na", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(2.3, 250, "S", color="black", fontsize=10, ha='center', va='bottom')

    save = True
    if save:
            plt.savefig("../../plots/comparison_S8_B1_S6_B6_beforeAfterExposure_NaRichArea.pdf",bbox_inches='tight',dpi=300)

    plt.show()

    #Same as before but with normalized counts to C. In this case, after the exposure, the counts in F are the highest
    #so I cannot simply get the maximum counts of the spectrum because before it's C and then F so I get the maximum 
    #in the range 0 to 0.5 where the C peak is
    df_p5_copy = df_p5.copy()
    df_p6_copy = df_p6.copy()
    
    subset_p5 = df_p5_copy.loc[0:0.5]
    subset_p6 = df_p6_copy.loc[0:0.5]
    max_index_p5 = subset_p5.iloc[:, 0].idxmax()
    max_p5 = df_p5_copy.loc[max_index_p5].iloc[0] 
    max_index_p6 = subset_p6.iloc[:, 0].idxmax()
    max_p6 = df_p6_copy.loc[max_index_p6].iloc[0] 

    df_p5_copy.Counts = df_p5_copy.Counts/max_p5
    df_p6_copy.Counts = df_p6_copy.Counts/max_p6

    fig, ax = plt.subplots()
    ax.plot(df_p5_copy.index,df_p5_copy.Counts,color="blue",label="Virgin Bakelite")
    ax.plot(df_p6_copy.index,df_p6_copy.Counts,color="red",alpha=0.8,linestyle='--',label="HV electrode after GIF++ aging")
    ax.grid(True,'both',alpha=0.4)
    ax.set_xlabel("Energy (keV)")
    ax.set_ylabel("Counts")
    ax.set_xlim(0,4)
    #ax.set_ylim(0,1.5)
    plt.text(0.26, 1.05, "C", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.38, 0.4, "N", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.51, 0.5, "O", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(0.7, 2.35, "F", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(1.04, 0.9, "Na", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(2.3, 0.15, "S", color="black", fontsize=10, ha='center', va='bottom')

    save = True
    if save:
            plt.savefig("../../plots/comparison_S8_B1_S6_B6_beforeAfterExposure_NaRichArea_normalized.pdf",bbox_inches='tight',dpi=300)

    plt.show()

    p7 = Path("~/marieCurie/EcoRPCchem/data/bakelite/S7/S7_B0/csv_spectra_S7_B0/Area 1 10 kV/EDS Spot 1_1_cleanSpectrum_df.csv").expanduser() #input file path
    
    df_p7 = pd.read_csv(p7, index_col=0)
    #df_p8 = pd.read_csv(p8, index_col=0)

    #Broken y axis
    fig, (ax_top, ax_bot) = plt.subplots(
        2,1,
        sharex=True,
        gridspec_kw={
            'height_ratios': [1,2],
            'hspace': 0.05
        }
    )
    
    for ax in (ax_top, ax_bot):
        ax.plot(df_p7.index,df_p7.Counts,color="red",alpha=0.8,linestyle='--',label="Defect")
        #ax.plot(df_p8.index,df_p8.Counts,color="blue",label="Virgin material")
        ax.grid(True,'both',alpha=0.4)

    ax_bot.set_xlim(0,5)
    ax_top.set_xlim(0,5)
    ax_bot.set_ylim(0,300)
    ax_top.set_ylim(300,30000)
    ax_top.spines["bottom"].set_visible(False)
    ax_bot.spines["top"].set_visible(False)
    ax_top.tick_params(bottom=False)
    ax_top.tick_params(labelbottom=False)
    
    #Create y axis line break
    d = .5
    kwargs = dict(
        marker=[(-1, -d), (1, d)],
        markersize=12,
        linestyle="none",
        color="k",
        mec="k",
        mew=1,
        clip_on=False,
    )

    ax_top.plot([0, 1], [0, 0], transform=ax_top.transAxes, **kwargs)
    ax_bot.plot([0, 1], [1, 1], transform=ax_bot.transAxes, **kwargs)
    
    #Set labels
    ax_bot.set_xlabel("Energy (keV)")
    ax_bot.set_ylabel("Counts")
    plt.xlim(0,4)
    ax_top.legend()
    #Write element names, hardcoded to make it easier since anyway this is only to show one or two examples
    ax_top.text(0.26, 6.5e+3, "C", color="black", fontsize=10, ha='center', va='bottom')
    #ax_top.text(0.38, 2.5e+3, "N", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.51, 3e+3, "O", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(0.7, 2.8e+4, "F", color="black", fontsize=10, ha='center', va='bottom')
    ax_top.text(1.04, 1.5e+4, "Na", color="black", fontsize=10, ha='center', va='bottom')
    plt.text(2.3, 250, "S", color="black", fontsize=10, ha='center', va='bottom')

    save = True
    if save:
            plt.savefig("../../plots/comparison_S7_B0_GND_defectbeforeAfterExposure_NaRichArea.pdf",bbox_inches='tight',dpi=300)

    plt.show()

    """
    #Draw element names
    for peak in validPeakindicesNames:
        x = spectrum.index[peak["idx"]]
        y = cleanSpectrum[peak["idx"]]

        target_ax = ax_top if y > 4000 else ax_bot

        target_ax.scatter(x, y, color="red", s=20)

        target_ax.text(
            x,
            y + (0.1*y),
            peak["element"],
            rotation=90,
            ha="center",
            fontsize=8
        )
    """
    

if __name__ == "__main__":
    main()