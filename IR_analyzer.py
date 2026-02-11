import pandas as pd
import matplotlib.pyplot as plt
import os

def visualize_ir_spectrum(file_path):
    """
    Reads an IR spectrum CSV file and plots it.
    The file structure:
    Line 1: Comments
    Line 2: Headers (cm-1, A)
    Lines 3+: Data
    """
    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return

    # Read CSV, skip the first comment line
    try:
        df = pd.read_csv(file_path, skiprows=1)
        
        # Plotting
        plt.figure(figsize=(10, 6))
        plt.plot(df['cm-1'], df['A'], color='blue', linewidth=1.5)
        
        # IR Spectra are traditionally plotted with decreasing wavenumber (cm-1) on the x-axis
        plt.gca().invert_xaxis()
        
        # Labels and title
        plt.xlabel('Wavenumber (cm$^{-1}$)', fontsize=12)
        plt.ylabel('Absorbance (A)', fontsize=12)
        plt.title(f'IR Spectrum: {os.path.basename(file_path)}', fontsize=14)
        plt.grid(True, linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.show()
        
    except Exception as e:
        print(f"An error occurred during visualization: {e}")

if __name__ == "__main__":
    # Define path to the target sample file
    sample_file = r"RawData/PDMS-CB_1/PDMS-CB 0.5 A-1.csv"
    
    # Run visualization
    visualize_ir_spectrum(sample_file)
