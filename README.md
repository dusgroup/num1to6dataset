# 数字 1~6 数据集

该数据集包含了数字 1 到 6 的在货架上图像数据，适用于图像分类任务。每个图像包括多个数字。

## 数据集结构
数据集目录结构如下：

```
dataset/
├── images
|   ├── train/
|   └── test/
└── labes/
    ├── train/
    └── test/
```
- `images/train/`：包含训练集图像。
- `images/test/`：包含测试集图像。
- `labels/train/`：包含训练集图像对应的标签文件。
- `labels/test/`：包含测试集图像对应的标签文件。

## 图像格式
图像文件采用常见的图像格式（JPEG），分辨率为 640x480 像素。

## 标签格式
标签文件为文本格式，每行包含图像中每个数字的类别和位置，格式如下：
```
<class_id> <x_center> <y_center> <width> <height>
```
- `<class_id>`：数字类别（0-5，分别代表 1-6）。
- `<x_center>`：边界框中心的 x 坐标（相对于图像宽度的比例）。
- `<y_center>`：边界框中心的 y 坐标（相对于图像高度的比例）。
- `<width>`：边界框的宽度（相对于图像宽度的比例）。
- `<height>`：边界框的高度（相对于图像高度的比例）。


## 使用说明

`data.yaml`: 数据配置文件

```yaml
path: ./dataset  # 数据集路径
train: images/train  # 训练集图像路径
val: images/test  # 测试集图像路径

nc: 6  # 类别数量
names: 
  0: huoxiang1
  1: huoxiang2
  2: huoxiang3
  3: huoxiang4
  4: huoxiang5
  5: huoxiang6
```
- `path`：数据集的根路径。
- `train`：训练集图像的相对路径。
- `val`：验证集图像的相对路径。
- `nc`：类别数量，这里为 6。
- `names`：类别名称映射，从 0 到 5 分别对应货箱 1 到 6。





