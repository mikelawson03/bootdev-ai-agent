from functions.write_file import write_file

def print_results(working_dir, file_path, content):
  print(f"Results for {file_path}:\n{write_file(working_dir, file_path, content)}")

def main():
  print_results("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
  print_results("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
  print_results("calculator", "/tmp/temp.txt", "this should not be allowed")
  

if __name__ == "__main__":
  main()