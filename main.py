import pandas as pd
import os
import sys
import heat
import scatter
import line
import bar

def load_data():
    csv_filename = 'Video_Games_Sales_as_at_22_Dec_2016.csv'
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, csv_filename)

    if not os.path.exists(file_path):
        print(f"ERROR: Could not find '{csv_filename}'")
        return None

    print(f"Loading data from: {file_path}...")
    df = pd.read_csv(file_path)
    
    df = df.dropna(subset=['Year_of_Release', 'Global_Sales'])
    df['Year_of_Release'] = df['Year_of_Release'].astype(int)
    
    print("Data loaded successfully.\n")
    return df

def main():
    print("==========================================")
    print("   PROJECT GREENLIGHT: TEAM TIMELESS      ")
    print("==========================================\n")
    
    df = load_data()
    if df is None:
        return

    input("Press Enter to launch Member 1 (Regional Analyst)...")
    heat.run_analysis(df)
    
    input("\nPress Enter to launch Member 2 (Risk Manager)...")
    scatter.run_analysis(df)
    
    input("\nPress Enter to launch Member 3 (Lifecycle Analyst)...")
    line.run_analysis(df)
    
    input("\nPress Enter to launch Member 4 (Corporate Strategist)...")
    bar.run_analysis(df)
    
    print("\n==========================================")
    print("   ALL ANALYSES COMPLETED.")
    print("==========================================")

if __name__ == "__main__":
    main()