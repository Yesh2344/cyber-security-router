import os
import sys

def check_dependencies:
 # Check if all dependencies are installed
 dependencies = ['jadx', 'apktool', 'Frida', 'IDA Pro']
 for dependency in dependencies:
 if not os.system('which ' + dependency) == 0:
 print(dependency + ' is not installed')
 sys.exit(1)

def main:
 check_dependencies
if __name__ == '__main__':
 main