
import argparse
parser=argparse.ArgumentParser()
parser.add_argument(
    "--verbose",
    action="store_true"
)
args=parser.parse_args()
if args.verbose:
    print("显示详细信息")
else:
    print("普通模式")