import argparse
import sys
import shutil
from datetime import datetime
from pathlib import Path


def move_file(item, target_dir, dry_run):
    if not dry_run:
        target_dir.mkdir(exist_ok=True)
    target_path = target_dir / item.name
    number = 1

    while target_path.exists():
        new_name = item.stem + f"_{number}" + item.suffix
        target_path = target_dir / new_name
        number += 1

    if dry_run:
        print(f"准备移动: {item.name} -> {target_path}")
    else:
        shutil.move(item, target_path)

        
def main():
    parser = argparse.ArgumentParser(
        description="python文件整理器"
    )
    parser.add_argument(
        "--path",
        default=".",
        help="指定要整理的目录"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只浏览,不实际移动文件"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="显示详细信息"
    )
    parser.add_argument(
        "--by",
        choices=["ext", "date"],
        default="ext",
        help="选择整理方式"
    )
    args = parser.parse_args()
    path = Path(args.path)
    if not path.exists() or not path.is_dir():
        print("错误: 指定的路径不存在或不是文件夹") 
        sys.exit(1)
    if args.by == "ext":
        print("按照扩展名整理")
    elif args.by == "date":
        print("按照日期整理")
    for item in path.iterdir():
        if item.resolve() == Path(__file__).resolve():
            continue
        if item.is_file():
            if args.verbose:
                print(item.suffix)
            if args.by == "date":
                file_time = datetime.fromtimestamp(item.stat().st_mtime)
                file_date = file_time.strftime("%Y-%m-%d")
                target_dir = path / file_date
                move_file(item, target_dir, args.dry_run)
            elif args.by == "ext":
                if item.suffix in [".jpg", ".jpeg", ".png", ".gif"]:
                    if args.verbose:
                        print("这是图片", item.name)
                    target_dir = path / "图片"
                    move_file(item, target_dir, args.dry_run)
                elif item.suffix in [".txt", ".md", ".pdf", ".docx"]:
                    if args.verbose:
                        print("这是文档", item.name)
                    target_dir = path / "文档"
                    move_file(item, target_dir, args.dry_run)
                elif item.suffix in [".mp4", ".mov", ".mkv"]:
                    if args.verbose: 
                        print("这是视频", item.name)
                    target_dir = path / "视频"
                    move_file(item, target_dir, args.dry_run)
                elif item.suffix in [".mp3", ".wav"]:
                    if args.verbose: 
                        print("这是音频", item.name)
                    target_dir = path / "音频"
                    move_file(item, target_dir, args.dry_run)
                else:
                    if args.verbose: 
                        print("这是其他文件", item.name)
                    target_dir = path / "其他"
                    move_file(item, target_dir, args.dry_run)
if __name__ == "__main__":
    main()