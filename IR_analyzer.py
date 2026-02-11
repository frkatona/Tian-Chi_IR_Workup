import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

def visualize_ir_spectrum(file_path, ax=None, label=None):
    """
    Reads an IR spectrum CSV file and plots it on an axes object.
    """
    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return

    try:
        df = pd.read_csv(file_path, skiprows=1)
        
        if ax is None:
            plt.figure(figsize=(10, 6))
            ax = plt.gca()
            
        ax.plot(df['cm-1'], df['A'], linewidth=1.5, label=label or os.path.splitext(os.path.basename(file_path))[0])
        
        # Standard IR plotting convention
        if not ax.xaxis_inverted():
            ax.invert_xaxis()
        
        ax.set_xlabel('Wavenumber (cm$^{-1}$)', fontsize=12)
        ax.set_ylabel('Absorbance (A)', fontsize=12)
        ax.grid(True, linestyle='--', alpha=0.7)
        
    except Exception as e:
        print(f"An error occurred while reading {file_path}: {e}")

def visualize_all_in_dir(directory_path):
    """
    Plots all IR spectrum CSVs in a directory on the same axes.
    """
    # Get all .csv files in the directory
    csv_files = glob.glob(os.path.join(directory_path, "*.csv"))
    
    if not csv_files:
        print(f"No CSV files found in {directory_path}")
        return

    plt.figure(figsize=(12, 8))
    ax = plt.gca()
    
    for file in csv_files:
        visualize_ir_spectrum(file, ax=ax)
    
    plt.title(f'Combined IR Spectra: {os.path.basename(directory_path)}', fontsize=14)
    plt.legend(loc='best', fontsize=10)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Path to the raw data folder
    data_dir = r"RawData/PDMS-CB_1"
    
    # Run multi-spectrum visualization
    visualize_all_in_dir(data_dir)
