
import argparse
parser=argparse.ArgumentParser()
parser.add_argument(
    "--by",
    choices=["ext","date"],
    default="ext"
)
args=parser.parse_args()
print(args.by)