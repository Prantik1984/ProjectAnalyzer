import argparse
import os
import sys

from Operators.DirectoryOperator import DirectoryOperator
def main():
    parser = argparse.ArgumentParser(
    )

    parser.add_argument(
        "--folder",
        type=str,
        required=True,
        help="The folder to scan"
    )

    parser.add_argument(
        "--language",
        type=str,
        required=True,
        help="Programming language"
    )

    args = parser.parse_args()

    if args.language == None or args.folder == None:
        parser.print_help()

    if os.path.isdir(args.folder) == False:
        print("The folder does not exist")
        sys.exit(0)

    directory_operator = DirectoryOperator(args.folder)
    directory_operator.scan_codefiles()





if __name__ == '__main__':
    main()

