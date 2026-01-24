import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
  try:
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    
    ## Checks that target file falls within working directory (whether or not it exists)
    if not valid_target_path:
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    ## Checks if target file path exists
    if not os.path.isfile(target_path):
      return f'Error: "{file_path}" does not exist or is not a regular file'

    ## Checks if file is a Python file
    if file_path[-3:] != ".py":
      return f'Error: "{file_path}" is not a Python file'
    
    ## Subprocess to run file
    command = ["python", target_path]
    if args != None:
      command.extend(args)
    sub_result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    
    ## check for non-zero return code
    try: 
      sub_result.check_returncode()
    except:
      return f'Process exited with code {sub_result.returncode}'

    ##check for empty stout and stderr
    if sub_result.stdout == '' and sub_result.stderr == '':
      return " No output produced"

    ## return stdout and stderr
    response_string = ''
    if sub_result.stdout != '':
      response_string += f'STDOUT: {sub_result.stdout} '
    if sub_result.stderr != '':
      response_string += f"STDERR: {sub_result.stderr}"

    return response_string
    # return list(map(lambda x: x.split('='), sub_result))

  except Exception as e:
    return f"Error: executin Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
  name="run_python_file",
  description="Runs Python file at provided path, provided it exists and is a valid Python file",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
      "file_path": types.Schema(
        type=types.Type.STRING,
        description="File path to Python file to run, relative to the working directory",
      ),
      "args": types.Schema(
        type=types.Type.ARRAY,
        items = types.Schema(type = types.Type.STRING),
        description="List of optional arguments to pass to function along with the file path"
      )
    },
    required=["file_path"]
  )
)