from international_string_length import get_display_length, get_byte_length, get_character_count
import subprocess
from datetime import datetime
import os


def get_mac_last_opened_time(file_path):
    """
    Retrieves the 'kMDItemLastUsedDate' attribute for a file on macOS.
    
    Args:
        file_path (str): The path to the file.
        
    Returns:
        datetime: The last opened time in the local timezone, or None if not available.
    """
    try:
        cmd = ['mdls', '-name', 'kMDItemLastUsedDate', file_path]
        output = subprocess.check_output(cmd, encoding='utf-8')
        
        if "=" in output:
            date_str = output.split('=')[1].strip().replace('"', '')
            if date_str == "(null)":
                return None
            
            try:
                dt_object_utc = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S %z')
                local_timezone = datetime.now().astimezone().tzinfo
                dt_object_local = dt_object_utc.astimezone(local_timezone)
                return dt_object_local
            except ValueError:
                # Handle cases where the format might be different
                print(f"Could not parse date string: {date_str}")
                return None
        
    except subprocess.CalledProcessError as e:
        print(f"Error calling mdls: {e}")
    except FileNotFoundError:
        print(f"mdls command not found or file path invalid: {file_path}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        
file_path = '/Volumes/cache/untitled folder/TEENFIDELITY Hannah Hays Fucked By Her Dirtbag Step-Brother .mp4' # Replace with your actual file path
last_opened = get_mac_last_opened_time(file_path)

if last_opened:
    print(f"'{file_path}' was last opened on: {last_opened.strftime('%Y-%m-%d')}")
else:
    print(f"Could not determine last opened time for '{file_path}'.")


directory_path = "/Volumes/cache/untitled folder"  # Replace with your directory path

try:
    for item_name in os.listdir(directory_path):
        if "contrast" in item_name.lower():
            print("")
        file_name_length = get_display_length(item_name)
        full_path = os.path.join(directory_path, item_name)
        print_item_name = item_name.encode('utf-8').decode('utf-8')
        # print(f"{print_item_name} {len(print_item_name)}")
        if os.path.isfile(full_path):
            try:
                last_opened = get_mac_last_opened_time(full_path).strftime('%Y-%m-%d')
            except:
                last_opened = ""
            print(f"{print_item_name:132}| {last_opened}")
        elif os.path.isdir(full_path):
            print(f"Directory: {item_name}")
except FileNotFoundError:
    print(f"Error: Directory '{directory_path}' not found.")
except Exception as e:
    print(f"An error occurred: {e}")
