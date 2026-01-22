import os
import cv2
import numpy as np

# 数据集根目录
dataset_root = 'd:/桌面/num1to6dataset'

# 检查数据集结构
def check_dataset_structure():
    print('=== 检查数据集结构 ===')
    
    # 检查图片目录
    train_images_dir = os.path.join(dataset_root, 'images', 'train')
    test_images_dir = os.path.join(dataset_root, 'images', 'test')
    
    # 检查标签目录
    train_labels_dir = os.path.join(dataset_root, 'labels', 'train')
    test_labels_dir = os.path.join(dataset_root, 'labels', 'test')
    
    # 检查目录是否存在
    print(f'训练图片目录: {train_images_dir} - {os.path.exists(train_images_dir)}')
    print(f'测试图片目录: {test_images_dir} - {os.path.exists(test_images_dir)}')
    print(f'训练标签目录: {train_labels_dir} - {os.path.exists(train_labels_dir)}')
    print(f'测试标签目录: {test_labels_dir} - {os.path.exists(test_labels_dir)}')
    
    # 统计文件数量
    train_images = [f for f in os.listdir(train_images_dir) if f.endswith('.jpg')]
    test_images = [f for f in os.listdir(test_images_dir) if f.endswith('.jpg')]
    train_labels = [f for f in os.listdir(train_labels_dir) if f.endswith('.txt')]
    test_labels = [f for f in os.listdir(test_labels_dir) if f.endswith('.txt')]
    
    print(f'训练图片数量: {len(train_images)}')
    print(f'测试图片数量: {len(test_images)}')
    print(f'训练标签数量: {len(train_labels)}')
    print(f'测试标签数量: {len(test_labels)}')
    
    return train_images, test_images, train_labels, test_labels

# 检查标签文件格式
def check_label_format(labels_dir, images_dir):
    print('\n=== 检查标签文件格式 ===')
    
    label_files = [f for f in os.listdir(labels_dir) if f.endswith('.txt')]
    errors = []
    
    for label_file in label_files[:10]:  # 只检查前10个标签文件
        label_path = os.path.join(labels_dir, label_file)
        image_file = label_file.replace('.txt', '.jpg')
        image_path = os.path.join(images_dir, image_file)
        
        # 检查对应的图片是否存在
        if not os.path.exists(image_path):
            errors.append(f'标签文件 {label_file} 对应的图片 {image_file} 不存在')
            continue
        
        # 读取标签文件
        try:
            with open(label_path, 'r') as f:
                lines = f.readlines()
            
            # 检查标签格式
            for line in lines:
                parts = line.strip().split()
                if len(parts) != 5:
                    errors.append(f'标签文件 {label_file} 格式错误: {line}')
                    break
                
                # 检查类别ID是否在0-5之间
                class_id = int(parts[0])
                if class_id < 0 or class_id > 5:
                    errors.append(f'标签文件 {label_file} 类别ID错误: {class_id}')
                    break
                
                # 检查坐标是否在0-1之间
                coords = list(map(float, parts[1:]))
                for coord in coords:
                    if coord < 0 or coord > 1:
                        errors.append(f'标签文件 {label_file} 坐标错误: {coord}')
                        break
        except Exception as e:
            errors.append(f'读取标签文件 {label_file} 时出错: {str(e)}')
    
    if errors:
        print('发现以下错误:')
        for error in errors:
            print(f'- {error}')
    else:
        print('标签文件格式检查通过')

# 显示一些图片和标签
def show_sample_images(images_dir, labels_dir, num_samples=5):
    print('\n=== 显示样本图片 ===')
    
    image_files = [f for f in os.listdir(images_dir) if f.endswith('.jpg')]
    sample_files = image_files[:num_samples]
    
    for image_file in sample_files:
        image_path = os.path.join(images_dir, image_file)
        label_file = image_file.replace('.jpg', '.txt')
        label_path = os.path.join(labels_dir, label_file)
        
        # 读取图片
        try:
            img = cv2.imread(image_path)
            if img is None:
                print(f'无法读取图片: {image_file}')
                continue
            
            # 读取标签
            if os.path.exists(label_path):
                with open(label_path, 'r') as f:
                    lines = f.readlines()
                
                # 绘制边界框
                height, width = img.shape[:2]
                for line in lines:
                    parts = line.strip().split()
                    class_id = int(parts[0])
                    x_center = float(parts[1]) * width
                    y_center = float(parts[2]) * height
                    box_width = float(parts[3]) * width
                    box_height = float(parts[4]) * height
                    
                    # 计算边界框坐标
                    x1 = int(x_center - box_width / 2)
                    y1 = int(y_center - box_height / 2)
                    x2 = int(x_center + box_width / 2)
                    y2 = int(y_center + box_height / 2)
                    
                    # 绘制边界框
                    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(img, str(class_id), (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            
            # 显示图片信息
            print(f'图片: {image_file}, 尺寸: {img.shape[1]}x{img.shape[0]}')
            if os.path.exists(label_path):
                print(f'标签: {label_file}, 目标数量: {len(lines)}')
            else:
                print(f'标签文件不存在: {label_file}')
            
        except Exception as e:
            print(f'处理图片 {image_file} 时出错: {str(e)}')

if __name__ == '__main__':
    # 检查数据集结构
    train_images, test_images, train_labels, test_labels = check_dataset_structure()
    
    # 检查标签格式
    train_labels_dir = os.path.join(dataset_root, 'labels', 'train')
    train_images_dir = os.path.join(dataset_root, 'images', 'train')
    check_label_format(train_labels_dir, train_images_dir)
    
    # 显示样本图片
    show_sample_images(train_images_dir, train_labels_dir)
    
    print('\n=== 数据集测试完成 ===')
