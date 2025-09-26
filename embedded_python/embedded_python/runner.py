import os
import sys
import subprocess

def main():
    bin_path = os.path.join(os.path.dirname(__file__), '../bin/micropython')
    if not os.path.exists(bin_path):
        print('MicroPython binary not found.')
        sys.exit(1)
    args = sys.argv[1:]
    subprocess.run([bin_path] + args)
