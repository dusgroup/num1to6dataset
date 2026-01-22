import os
import random
import shutil

# 目录路径
train_images = 'images/train'
train_labels = 'labels/train'
val_images = 'images/val'
val_labels = 'labels/val'

# 获取训练集所有图片文件
files = []
for f in os.listdir(train_images):
    if f.endswith(('.jpg', '.jpeg', '.png', '.bmp')):
        files.append(f)

print(f"训练集共有 {len(files)} 个文件")

# 计算验证集大小（10%）
val_count = int(len(files) * 0.1)
print(f"将移动 {val_count} 个文件到验证集")

# 随机选择文件
val_files = random.sample(files, val_count)

# 移动文件
moved_count = 0
for f in val_files:
    # 图片文件
    img_src = os.path.join(train_images, f)
    img_dst = os.path.join(val_images, f)
    
    # 标签文件
    lbl_src = os.path.join(train_labels, f.rsplit('.', 1)[0] + '.txt')
    lbl_dst = os.path.join(val_labels, f.rsplit('.', 1)[0] + '.txt')
    
    # 检查文件是否存在
    if os.path.exists(img_src) and os.path.exists(lbl_src):
        try:
            shutil.move(img_src, img_dst)
            shutil.move(lbl_src, lbl_dst)
            moved_count += 1
            if moved_count % 50 == 0:
                print(f"已移动 {moved_count}/{val_count} 个文件")
        except Exception as e:
            print(f"移动文件 {f} 时出错: {e}")

print(f"完成！共移动 {moved_count} 个文件到验证集")