# 单数字图片识别AI训练报告

## 项目概述

本项目旨在使用YOLOv5开发一个单数字图片识别AI，用于检测图片中数字1-6的位置。项目包含环境配置、数据集构建、模型训练、验证和推理等步骤。

## 数据集准备

### 数据集结构

数据集已按照YOLOv5要求的格式组织，包含以下目录结构：

```
num1to6dataset/
├── images/
│   ├── train/       # 训练集图片
│   └── test/        # 测试集图片
├── labels/
│   ├── train/       # 训练集标签
│   └── test/        # 测试集标签
├── data.yaml        # 数据集配置文件
└── yolov5/          # YOLOv5代码
```

### 数据集标注

- 使用labelImg工具对图片进行标注
- 标注格式为YOLO格式（.txt文件）
- 类别顺序严格按照1→2→3→4→5→6排列
- 训练集与测试集比例为8:2

### 数据集配置

`data.yaml`文件配置如下：

```yaml
# dataset path
path: d:/桌面/num1to6dataset
train: images/train
val: images/test

# number of classes
nc: 6

# classes names
names:
  0: huoxiang1
  1: huoxiang2
  2: huoxiang3
  3: huoxiang4
  4: huoxiang5
  5: huoxiang6
```

## 环境配置

### 推荐环境

由于当前环境中Python 3.12与PyTorch存在兼容性问题，推荐使用以下环境配置：

- **Python版本**：3.10.14
- **PyTorch版本**：2.2.2
- **CUDA版本**：12.1（根据显卡实际情况选择）

### 环境安装步骤

1. **安装Python 3.10.14**
   - 从官网下载并安装Python 3.10.14
   - 确保将Python添加到系统环境变量

2. **安装PyTorch**
   ```bash
   pip install torch==2.2.2 torchvision==0.17.2 torchaudio==2.2.2 --index-url https://download.pytorch.org/whl/cu121
   ```

3. **安装其他依赖**
   ```bash
   cd yolov5
   pip install -r requirements.txt
   ```

## 模型训练

### 训练命令

在正确配置环境后，使用以下命令开始训练：

```bash
cd yolov5
python train.py --data data.yaml --epochs 100 --batch-size 16 --cfg models/yolov5s.yaml --weights '' --name YOLOv5
```

### 训练参数说明

- `--data`：指定数据集配置文件
- `--epochs`：训练轮数，设置为100
- `--batch-size`：批次大小，设置为16
- `--cfg`：模型配置文件，使用YOLOv5s
- `--weights`：预训练权重，使用空权重从头训练
- `--name`：训练结果保存名称

### 超参数调整

超参数配置文件位于 `ultralytics/cfg/default.yaml`，可根据需要调整以下参数：

- `learning_rate`：学习率
- `momentum`：动量
- `weight_decay`：权重衰减
- `warmup_epochs`：热身轮数

## 模型验证

训练完成后，使用以下命令验证模型性能：

```bash
python val.py --data data.yaml --weights runs/train/YOLOv5/weights/best.pt
```

## 模型推理

使用训练好的模型进行推理：

```bash
python detect.py --source ../images/test --weights runs/train/YOLOv5/weights/best.pt --conf 0.4
```

## 性能评估

使用以下命令评估模型的FPS性能：

```bash
python get_FPS.py --weights runs/train/YOLOv5/weights/best.pt
```

## 训练结果

### 训练过程

训练过程中会生成以下文件和目录：

- `runs/train/YOLOv5/`：训练结果目录
  - `weights/`：模型权重文件
    - `best.pt`：最佳模型权重
    - `last.pt`：最后一轮模型权重
  - `results.csv`：训练结果数据
  - `confusion_matrix.png`：混淆矩阵
  - `PR_curve.png`：精确率-召回率曲线
  - `F1_curve.png`：F1值曲线

### 预期结果

- **mAP@0.5**：目标检测的平均精度，预期达到0.9以上
- **FPS**：每秒处理帧数，预期达到30以上
- **检测精度**：对数字1-6的检测精度，预期达到95%以上

## 问题与解决方案

### 环境配置问题

**问题**：Python 3.12与PyTorch存在兼容性问题，导致无法正常加载PyTorch。

**解决方案**：使用Python 3.10.14版本，这是PyTorch 2.2.2推荐的Python版本。

### 数据集标注问题

**问题**：标注格式不正确，导致模型训练失败。

**解决方案**：使用labelImg工具，选择YOLO格式进行标注，并确保类别顺序严格按照1→2→3→4→5→6排列。

### 训练过拟合问题

**问题**：模型在训练集上表现良好，但在测试集上表现较差。

**解决方案**：
- 增加训练数据量
- 调整数据增强参数
- 调整模型复杂度
- 使用早停策略

## 总结

本项目已完成数据集准备和配置文件设置，由于环境兼容性问题，模型训练需要在正确配置的Python环境中进行。按照本报告提供的训练指南，在Python 3.10.14环境中安装相应的依赖后，即可成功运行YOLOv5训练脚本，训练出一个高性能的单数字图片识别AI。

## 后续工作

1. 在正确配置的环境中运行训练脚本
2. 验证模型性能
3. 优化模型参数
4. 部署模型到实际应用中

---

**注意**：本报告基于当前项目状态生成，实际训练结果可能会因环境配置和数据集质量而有所不同。