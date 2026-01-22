from functions.get_files_info import get_files_info

def print_results(working_dir, directory):
  if directory == ".":
    dir_name = "'current'"
  else:
    dir_name = directory
  print(f"Results for {dir_name}:\n{get_files_info(working_dir, directory).rstrip()}")


print_results("calculator", ".")
print_results("calculator", "pkg")
print_results("calculator", "/bin")
print_results("calculator", "../")