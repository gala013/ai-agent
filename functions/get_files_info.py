import os
class Error(Exception):
    pass

def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_directory_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_directory_abs,directory))
    valid_target_dir = target_dir == working_directory_abs
    
    if not os.path.isdir(directory):
        raise Error(f'"{directory}" is not a directory')
    if not valid_target_dir:
        raise Error(f'Cannot list "{directory}" as it is outside the permitted working directory')
    
    try:
        return f'Success: "{directory}" is within the working directory'
    except Error as e:
        return f"Error: {e}"