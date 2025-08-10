import os
from pathlib import Path

default_template_path = "E:\Repo\PPTBuddy\Template\Test1.pptx" 
default_data_path = "E:\Repo\PPTBuddy\Data"

def list_files_in_dir(dir_path):
    if not os.path.isdir(dir_path):
        print
    
def path_validator(*args):
    path_dict = {}
    for path in args:
        path_dict[path] = os.path.exists(path.strip())
    
    print("PATH VALIDATION:\n")
    for key, value in path_dict.items():
        print(f"{key}: {value}")
    
def path_identifier():
    return os.path.abspath(__file__)

if __name__ == "__main__":
    path_validation = path_validator(default_data_path, default_template_path)
