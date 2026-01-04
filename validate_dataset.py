import os
import yaml
from pathlib import Path

def validate_dataset():
    data_yaml = 'data.yaml'
    
    with open(data_yaml, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    
    print("数据集配置:")
    print(f"  路径: {data['path']}")
    print(f"  训练集: {data['train']}")
    print(f"  验证集: {data['val']}")
    print(f"  类别数: {data['nc']}")
    print(f"  类别名称: {data['names']}")
    
    train_path = Path(data['path']) / data['train']
    val_path = Path(data['path']) / data['val']
    
    train_images = list(train_path.glob('*.jpg')) + list(train_path.glob('*.png'))
    val_images = list(val_path.glob('*.jpg')) + list(val_path.glob('*.png'))
    
    print(f"\n训练集图像数量: {len(train_images)}")
    print(f"验证集图像数量: {len(val_images)}")
    
    train_labels = list(Path(data['path']).glob('labels/train/*.txt'))
    val_labels = list(Path(data['path']).glob('labels/test/*.txt'))
    
    print(f"训练集标签数量: {len(train_labels)}")
    print(f"验证集标签数量: {len(val_labels)}")
    
    print("\n数据集验证完成!")

if __name__ == '__main__':
    validate_dataset()
