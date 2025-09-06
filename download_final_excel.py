#!/usr/bin/env python3
"""
Download final-excel.xlsx with your real OneDrive data and read last C column cell
"""

import requests
import time
import os
import hashlib
import random
import pandas as pd
import sys

# Set UTF-8 encoding for stdout
sys.stdout.reconfigure(encoding='utf-8')

# Your OneDrive share URL with the working method
ONEDRIVE_SHARE_URL = "https://1drv.ms/x/c/e39a7e130407c75b/EVvHBwQTfpoggONH0gAAAAABWxLOG04vlujs9qt5qCdfDQ?e=LkjH0p"

def read_last_c_cell(file_path):
    """Read the last row of column C from the رافعە sheet"""
    try:
        # Read all sheets
        df_all = pd.read_excel(file_path, sheet_name=None)
        
        # Get the sheet names as a list
        sheet_names = list(df_all.keys())
        print(f"Available sheets: {len(sheet_names)}")
        
        # Find the رافعە sheet by index (it's usually the second sheet)
        target_sheet = None
        target_sheet_index = None
        
        # Try to find the sheet with 1007 rows (رافعە sheet)
        for i, (sheet_name, df) in enumerate(df_all.items()):
            if df.shape[0] == 1007 and df.shape[1] == 9:  # رافعە sheet characteristics
                target_sheet = df
                target_sheet_index = i
                print(f"Found target sheet at index {i}, Shape: {df.shape}")
                break
        
        if target_sheet is None:
            print("رافعە sheet not found")
            return "Sheet not found"
        
        # Get the last row of column C (index 2)
        col_index = 2  # 0-based index for column C
        last_row_index = len(target_sheet) - 1  # Last row index
        
        if last_row_index >= 0 and col_index < len(target_sheet.columns):
            try:
                cell_value = target_sheet.iloc[last_row_index, col_index]
                print(f"Last row C column value in رافعە sheet (row {last_row_index + 1}): {cell_value}")
                
                if pd.notna(cell_value):
                    # Convert to string safely
                    try:
                        return str(cell_value)
                    except UnicodeEncodeError:
                        # If Unicode error, convert to ASCII
                        return str(cell_value).encode('ascii', 'replace').decode('ascii')
                else:
                    print("Last row C column is empty")
                    return "Empty"
            except Exception as e:
                print(f"Error reading cell value: {e}")
                return "Error reading cell"
        else:
            print("Sheet is empty or column C not found")
            return "Cell not found"
    except Exception as e:
        print(f"Error reading last C column cell: {e}")
        return "Error reading cell"

def download_final_excel():
    print("Downloading your real data as final-test.xlsx...")
    
    # Delete old file if it exists to ensure fresh download
    old_file = 'final-test.xlsx'
    if os.path.exists(old_file):
        os.remove(old_file)
        print(f"Removed old file: {old_file}")
    
    # Generate unique session parameters for aggressive cache busting
    session_id = hashlib.md5(str(time.time()).encode()).hexdigest()[:16]
    timestamp = int(time.time() * 1000)
    random_param = random.randint(100000, 999999)
    
    print(f"Session ID: {session_id}")
    print(f"Timestamp: {timestamp}")
    print(f"Random param: {random_param}")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': '*/*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Cache-Control': 'no-cache, no-store, must-revalidate, max-age=0',
        'Pragma': 'no-cache',
        'Expires': '0',
        'If-Modified-Since': 'Thu, 01 Jan 1970 00:00:00 GMT',
        'If-None-Match': '*'
    }
    
    try:
        # Use aggressive cache busting with multiple parameters
        url_with_cache_bust = ONEDRIVE_SHARE_URL + f"&download=1&_t={timestamp}&_s={session_id}&_r={random_param}&_cb={int(time.time())}"
        print(f"Downloading with aggressive cache-busting...")
        
        response = requests.get(url_with_cache_bust, headers=headers, timeout=30, allow_redirects=True)
        print(f"Status: {response.status_code}")
        print(f"Content-Type: {response.headers.get('content-type', 'unknown')}")
        print(f"File size: {len(response.content)} bytes")
        
        if response.status_code == 200 and len(response.content) > 10000:
            with open('final-test.xlsx', 'wb') as f:
                f.write(response.content)
            print("SUCCESS! Downloaded as final-test.xlsx")
            print(f"File size: {len(response.content)} bytes - Your real data!")
            
            # Read last C column cell after successful download
            last_c_value = read_last_c_cell('final-test.xlsx')
            print(f"LAST_C_VALUE: {last_c_value}")
            
            return True
        else:
            print("Download failed")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    download_final_excel()
