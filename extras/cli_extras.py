import argparse

def parse_args:
 parser = argparse.ArgumentParser(description='Cyber Security Router')
 parser.add_argument('--help', action='help', help='show this help message and exit')
 return parser.parse_args

def main:
 args = parse_args
 print('Cyber Security Router')
if __name__ == '__main__':
 main