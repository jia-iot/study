# Python 文件整理器
一个简单实用的 Python 文件管理工具，让文件整理变得更加轻松。
**在线体验：** [点击访问 Python 文件整理工具](https://jia-iot.github.io/study/)
## 环境要求
- Python 3.12(目前开发和测试使用的版本) 或者更高版本
- windows 系统（目前主要测试环境）
## 安装步骤
1. 克隆项目到本地
```powershell
git clone https://github.com/jia-iot/study.git
```
2. 进入项目目录
```powershell
cd study
```
3. 查看程序使用说明
```powershell
py tidy.py --help
```
## 使用示例
### 1.按照扩展名整理 
```powershell
py tidy.py --path "D:/example" --by ext
```
**注意：**请将`D:/example` 替换为自己实际需要整理的目录路径
### 2.按照日期整理
```powershell
py tidy.py --path "D:/example" --by date
```
**注意：**请将`D:/example` 替换为自己实际需要整理的目录路径
### 3.预览整理结果
```powershell
py tidy.py --path "D:/example" --by ext --dry-run
```
**注意：**请将`D:/example` 替换为自己实际需要整理的目录路径
## 4.已知限制
1. 目前不支持自动恢复已经移动的文件夹
2. 目前不支持自动删除重复的文件
## 项目截图
![文件整理器运行效果](tidy-preview.png)
## 项目介绍
本项目是一个基于 Python 的命令行文件整理工具，帮助用户自动整理指定目录中的文件，让文件管理更加方便。
## 功能介绍
- 按照扩展名整理文件
- 按照日期整理文件
- 自动处理重名文件
## 运行方法
**运行命令**
```powershell
py tidy.py --path D:/study/tidy_test --by ext
```
## 参数说明
|参数| 作用|
|---|---|
| `--path` |指定需要整理的目录|
|`--by` |选择整理方式，可选`ext`或`date`|
|`--dry-run` |只预览整理结果，不实际移动文件|
|`--verbose` |显示详细的整理信息|
## 注意事项
- 建议先使用 `--dry-run` 预览
- 确认无误后，再执行真正的文件移动。
<!-- Git 分支练习 -->