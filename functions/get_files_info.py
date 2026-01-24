import os
from google.genai import types

def get_files_info(working_directory, directory="."):
  try:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
    ## Checks that target directory falls within working directory (whether or not it exists)
    if not valid_target_dir:
      return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    ## Checks if target directory exists
    if not os.path.isdir(target_dir):
      return f'Error: "{directory}" is not a directory'
    
    file_info = ""
    for item in os.listdir(target_dir):
      size = os.path.getsize(os.path.normpath(os.path.join(target_dir, item)))
      is_dir = os.path.isfile(os.path.normpath(os.path.join(target_dir, item)))
      file_info += f"- {item}: file_size={size} is_dir={not is_dir}\n"
    return file_info

  except:
    return f"Error: Something went wrong"

schema_get_files_info = types.FunctionDeclaration(
  name="get_files_info",
  description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
      "directory": types.Schema(
        type=types.Type.STRING,
        description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
      )
    }
  )
)
