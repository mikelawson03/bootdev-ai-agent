from functions.get_file_content import get_file_content


def print_results(working_dir, file_path):
  print(f"Results for {file_path}:\n{get_file_content(working_dir, file_path)}")

def main():
  print_results("calculator", "lorem.txt")
  print_results("calculator", "main.py")
  print_results("calculator", "pkg/calculator.py")
  print_results("calculator", "/bin/cat")
  print_results("calculator", "pkg/does_not_exist.py")

if __name__ == "__main__":
  main()