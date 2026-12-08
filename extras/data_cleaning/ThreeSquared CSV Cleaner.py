"""
To run this script, move the raw .csv files you want cleaned into the input folder 
and run the script. Cleaned data is saved to the cleaned_data folder. Raw files 
that fail the cleaning script are not saved. Incomplete data is still saved and 
exceptions with incomplete data are generally handled. There is a currently  
unhandled edge case if the experiment is ended early with complete Flanker data
and no Simon data.
"""

import pandas as pd
from pathlib import Path
import numpy as np
import re



# File paths
cwd = Path().resolve()
input_folder = cwd / 'input'
output_folder = cwd / 'clean_data'

raw_data = list(input_folder.glob("*.csv"))
clean_data = list(output_folder.glob("*.csv"))

# Settings
overwrite_existing = False

        
        
        
def clean_csv(raw_file_path):
    
    def _clean_local_csv(df):
        
        #------------------------------#
        # Clean CSV with complete data #
        #------------------------------#
        def _clean_all_tasks_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
                df['piloting'] = df['piloting'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'expVersion',
                    'psychopyVersion',
                    'frameRate',
                    'expStart',
                    'Platform',
                    'piloting',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'stim2',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    
                    # Totals
                    'Fully Congruent Correct',
                    'Fully Congruent Incorrect',
                    'Fully Incongruent Correct',
                    'Fully Incongruent Incorrect',
                    'StimCongruent RespIncongruent Correct',
                    'StimCongruent RespIncongruent Incorrect',
                    'StimIncongruent RespCongruent Correct',
                    'StimIncongruent RespCongruent Incorrect',
                    'Total Correct',
                    'Total Incorrect',
                    'PracRepeats',
                    'Completion Time',
                    'Total Completion Time'
                    ]]
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name} | {e}')
                return None
            
            return df
        
        #--------------------------------------#
        # Clean CSV with incomplete Simon data #
        #--------------------------------------#
        def _clean_stroop_flanker_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
                df['piloting'] = df['piloting'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'expVersion',
                    'psychopyVersion',
                    'frameRate',
                    'expStart',
                    'Platform',
                    'piloting',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'stim2',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    
                    # Totals
                    'Fully Congruent Correct',
                    'Fully Congruent Incorrect',
                    'Fully Incongruent Correct',
                    'Fully Incongruent Incorrect',
                    'StimCongruent RespIncongruent Correct',
                    'StimCongruent RespIncongruent Incorrect',
                    'StimIncongruent RespCongruent Correct',
                    'StimIncongruent RespCongruent Incorrect',
                    'Total Correct',
                    'Total Incorrect',
                    'PracRepeats',
                    'Completion Time',
                    ]]
                
                nonlocal file_save_message
                file_save_message = f'Warning: {output_file_name} saved with incomplete Simon data.'
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name} Error: {e}')
                return None
            
            return df
    
        #--------------------------------------------------#
        # Clean CSV with incomplete Flanker data, no Simon #
        #--------------------------------------------------#
        def _clean_stroop_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
                df['piloting'] = df['piloting'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'expVersion',
                    'psychopyVersion',
                    'frameRate',
                    'expStart',
                    'Platform',
                    'piloting',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    
                    # Totals
                    'Fully Congruent Correct',
                    'Fully Congruent Incorrect',
                    'Fully Incongruent Correct',
                    'Fully Incongruent Incorrect',
                    'StimCongruent RespIncongruent Correct',
                    'StimCongruent RespIncongruent Incorrect',
                    'StimIncongruent RespCongruent Correct',
                    'StimIncongruent RespCongruent Incorrect',
                    'Total Correct',
                    'Total Incorrect',
                    'PracRepeats',
                    'Completion Time',
                    ]]
                
                nonlocal file_save_message
                file_save_message = f'Warning: {output_file_name} saved with incomplete Flanker data, and no Simon data.'
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name} Error: {e}')
                return None
            
            return df
        
        #-------------------------------------------------------------#
        # Clean CSV with incomplete Stroop data, no Flanker, no Simon #
        #-------------------------------------------------------------#
        def _clean_no_tasks_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
                df['piloting'] = df['piloting'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'expVersion',
                    'psychopyVersion',
                    'frameRate',
                    'expStart',
                    'Platform',
                    'piloting',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    ]]
                
                nonlocal file_save_message
                file_save_message = f'Warning: {output_file_name} saved with incomplete Stroop data, no flanker data, and no Simon data.'
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name} Error: {e}')
                return None
            
            return df
        
        
        #-------------------------------#
        # Determine complation and send #
        # to correct local csv cleaner  #
        #-------------------------------#
        if 'Final Score' not in df.columns:
            df = _clean_no_tasks_complete_csv(df)
        elif len(df['Final Score'].dropna()) == 3:
            df =_clean_all_tasks_complete_csv(df)
        elif len(df['Final Score'].dropna()) == 2:
            df= _clean_stroop_flanker_complete_csv(df)
        elif len(df['Final Score'].dropna()) == 1:
            df =_clean_stroop_complete_csv(df)
            
        return df
                
    def _clean_online_csv(df):
        
        #------------------------------#
        # Clean CSV with complete data #
        #------------------------------#
        def _clean_all_tasks_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'psychopyVersion',
                    'frameRate',
                    'Platform',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'stim2',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    
                    # Totals
                    'Fully Congruent Correct',
                    'Fully Congruent Incorrect',
                    'Fully Incongruent Correct',
                    'Fully Incongruent Incorrect',
                    'StimCongruent RespIncongruent Correct',
                    'StimCongruent RespIncongruent Incorrect',
                    'StimIncongruent RespCongruent Correct',
                    'StimIncongruent RespCongruent Incorrect',
                    'Total Correct',
                    'Total Incorrect',
                    'PracRepeats',
                    'Completion Time',
                    'Total Completion Time'
                    ]]
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name}. Error: {e}')
                df = None
                return
            
            return df
        
        #--------------------------------------#
        # Clean CSV with incomplete Simon data #
        #--------------------------------------#
        def _clean_stroop_flanker_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'psychopyVersion',
                    'frameRate',
                    'Platform',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'stim2',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    
                    # Totals
                    'Fully Congruent Correct',
                    'Fully Congruent Incorrect',
                    'Fully Incongruent Correct',
                    'Fully Incongruent Incorrect',
                    'StimCongruent RespIncongruent Correct',
                    'StimCongruent RespIncongruent Incorrect',
                    'StimIncongruent RespCongruent Correct',
                    'StimIncongruent RespCongruent Incorrect',
                    'Total Correct',
                    'Total Incorrect',
                    'PracRepeats',
                    'Completion Time',
                    ]]
                
                nonlocal file_save_message
                file_save_message = f'Warning: {output_file_name} saved with incomplete Simon data.'
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name} Error: {e}')
                return None
            
            return df
        
        #--------------------------------------------------#
        # Clean CSV with incomplete Flanker data, no Simon #
        #--------------------------------------------------#
        def _clean_stroop_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'psychopyVersion',
                    'frameRate',
                    'Platform',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    
                    # Totals
                    'Fully Congruent Correct',
                    'Fully Congruent Incorrect',
                    'Fully Incongruent Correct',
                    'Fully Incongruent Incorrect',
                    'StimCongruent RespIncongruent Correct',
                    'StimCongruent RespIncongruent Incorrect',
                    'StimIncongruent RespCongruent Correct',
                    'StimIncongruent RespCongruent Incorrect',
                    'Total Correct',
                    'Total Incorrect',
                    'PracRepeats',
                    'Completion Time',
                    ]]
                
                nonlocal file_save_message
                file_save_message = f'Warning: {output_file_name} saved with incomplete Flanker data, and no Simon data.'
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name} Error: {e}')
                return None
            
            return df
        
        #-------------------------------------------------------------#
        # Clean CSV with incomplete Stroop data, no Flanker, no Simon #
        #-------------------------------------------------------------#
        def _clean_no_tasks_complete_csv(df):
            try:
                df['Platform'] = df['Platform'].iloc[0]
              
                df = df.dropna(subset=['Task'])
                
                df = df.replace("[]", np.nan)
                
                df = df[[
                    # Experiment info
                    'ID',
                    'Session Number',
                    'date',
                    'expName',
                    'psychopyVersion',
                    'frameRate',
                    'Platform',
                    
                    # Trial data
                    'trial_type',
                    'stim',
                    'resp1',
                    'resp2',
                    'feedback1',
                    'feedback2',
                    'CRESP',
                    'RESP',
                    'RT',
                    'Timed Out',
                    'Trial',
                    'Score',
                    'ACC',
                    'PRACRIT',
                    'Task',
                    ]]
                
                nonlocal file_save_message
                file_save_message = f'Warning: {output_file_name} saved with incomplete Stroop data, no flanker data, and no Simon data.'
                
            except Exception as e:
                print(f'FAILED: Could not clean {raw_file_name} Error: {e}')
                return None
            
            return df
        
        
        #-------------------------------#
        # Determine complation and send #
        # to correct local csv cleaner  #
        #-------------------------------#
        if 'Final Score' not in df.columns:
            df = _clean_no_tasks_complete_csv(df)
        elif len(df['Final Score'].dropna()) == 3:
            df = _clean_all_tasks_complete_csv(df)
        elif len(df['Final Score'].dropna()) == 2:
            df =_clean_stroop_flanker_complete_csv(df)
        elif len(df['Final Score'].dropna()) == 1:
            df = _clean_stroop_complete_csv(df)
            
        return df
            
            
            
    
    #-------------------------------#
    # Load df, path, and file names #
    #-------------------------------#
    file_save_message = None
    
    raw_file_name = re.search(r'input/(.*)', str(raw_file_path)).group(1)
    
    try:
        df = pd.read_csv(raw_file_path)
    except pd.errors.EmptyDataError:
        print(f'FAILED: {raw_file_name} has no data.')
        return None
        
    # Get ID and session number to determine output file name and path
    try:
        ID = int(df['ID'].iloc[0])
        
        if ID == 0:
            print(f'FAILED: {raw_file_name} has an invalid ID or session number.')
            return None
        
        session = int(df['Session Number'].iloc[0])
        
        output_file_name = f'{ID}-{session}_ThreeSquared.csv'
        output_file_path = output_folder / output_file_name
        
    except Exception:
        print(f'FAILED: {raw_file_name} has an invalid ID or session number.')
        return None
    
    # Check if already cleaned
    if output_file_path in clean_data and not overwrite_existing:
        print(f'{raw_file_name} already cleaned as {output_file_name}. Skipping...')
        return
    
    
    
    
    #-------------------------------------------------------------------#
    # Determine platform and send to local or online cleaning function  #
    #-------------------------------------------------------------------#
    if not 'Trial' in df.columns or len(df[['Trial']].dropna()) == 0:
        print(f"FAILED: {raw_file_name} has no trial data.")
        return
    else:
        if df["Platform"].iloc[0] == "Local":
            df = _clean_local_csv(df)
        elif df["Platform"].iloc[0] == "Online":
            df = _clean_online_csv(df)
        else:
            print(f"FAILED: Could not determine platform for {raw_file_name}")
            return
            
        
        
    
    #-----------------#
    # Save cleaned df #
    #-----------------#
    try:
        if df is not None:
            df.to_csv(output_file_path, index=False)
            
            if output_file_path in clean_data and overwrite_existing:
                print(f'{raw_file_name} already cleaned as {output_file_name}. Overwriting...')
            else:
                print(f'{raw_file_name} cleaned as {output_file_name}')
                
            if file_save_message is not None:
                print(file_save_message)
            
    except Exception as e:
        print(f'FAILED: Could not save {output_file_name}. Error: {e}')
        return None
            



# Main script loop, send all raw data to cleaning function in numerical order        
raw_data.sort(key=lambda path: path.name)
            
for raw_file_path in raw_data:
    try:
        clean_csv(raw_file_path)
    except Exception as e:
        print(f'UNHANDLED EXCEPTION: {e}')
