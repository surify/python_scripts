import os.path
import subprocess
import sys
from pathlib import Path

"""
Compiles and runs a .c file.
Creates a directory 'bin' in the current working directory to store the compiled binary.

Usage:
Create an alias so that this script can be invoked by just a single command.
For example, set the alias like this.
> alias c="python3 ~/python_scripts/run-c.py"
and then use it like this from the directory containing the c file.
> c factorial.c

"""
def main():
    (filename, filepath) = validate_input()
    binary_directory = './bin'
    os.makedirs(binary_directory, exist_ok=True)
    binary_path = os.path.join(binary_directory, filepath.stem)
    compile_and_run(binary_path, filename)


def validate_input():
    if len(sys.argv) != 2:
        print(f'Usage: <command> <filepath/filename.c>')
        sys.exit(1)

    filename = sys.argv[1].strip()
    filepath = Path(filename)

    if filepath.suffix != '.c' or not filepath.exists() or not filepath.is_file():
        print(f'Provide a valid .c file path')
        sys.exit(1)

    return filename, filepath


def compile_and_run(binary_path: str, filename: str):
    compile_command = f'gcc -o {binary_path} {filename}'
    run_command = binary_path

    try:
        subprocess.run(
            compile_command.split(' '),
            capture_output=True,
            text=True,
            check=True,
        )
    except subprocess.CalledProcessError as e:
        print('printing error')
        print(e.stderr)
        sys.exit(1)

    subprocess.run(run_command)

if __name__ == '__main__':
    main()