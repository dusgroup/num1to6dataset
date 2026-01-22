import os
import json

# 数据集根目录
dataset_root = 'd:/桌面/num1to6dataset'

# 检查数据集结构
def validate_dataset():
    print('=== 开始验证数据集 ===')
    
    # 初始化结果字典
    results = {
        'dataset_structure': {},
        'label_validation': {},
        'statistics': {},
        'issues': []
    }
    
    # 检查目录结构
    print('\n1. 检查目录结构...')
    
    # 定义需要检查的目录
    directories = {
        'train_images': os.path.join(dataset_root, 'images', 'train'),
        'test_images': os.path.join(dataset_root, 'images', 'test'),
        'train_labels': os.path.join(dataset_root, 'labels', 'train'),
        'test_labels': os.path.join(dataset_root, 'labels', 'test')
    }
    
    # 检查目录是否存在
    for name, path in directories.items():
        exists = os.path.exists(path)
        results['dataset_structure'][name] = exists
        print(f'{name}: {exists}')
        if not exists:
            results['issues'].append(f'目录不存在: {path}')
    
    # 统计文件数量
    print('\n2. 统计文件数量...')
    
    file_counts = {}
    for name, path in directories.items():
        if os.path.exists(path):
            files = [f for f in os.listdir(path) if f.endswith(('.jpg', '.txt'))]
            file_counts[name] = len(files)
            print(f'{name}: {len(files)}')
        else:
            file_counts[name] = 0
    
    results['statistics']['file_counts'] = file_counts
    
    # 检查标签文件格式
    print('\n3. 检查标签文件格式...')
    
    label_directories = {
        'train': os.path.join(dataset_root, 'labels', 'train'),
        'test': os.path.join(dataset_root, 'labels', 'test')
    }
    
    label_issues = []
    total_labels = 0
    valid_labels = 0
    
    for split, label_dir in label_directories.items():
        if os.path.exists(label_dir):
            label_files = [f for f in os.listdir(label_dir) if f.endswith('.txt')]
            
            for label_file in label_files[:20]:  # 检查前20个标签文件
                total_labels += 1
                label_path = os.path.join(label_dir, label_file)
                
                try:
                    with open(label_path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                    
                    # 检查每个标签行
                    for line in lines:
                        parts = line.strip().split()
                        if len(parts) != 5:
                            label_issues.append(f'{split}/{label_file}: 标签格式错误 - {line}')
                            break
                        
                        # 检查类别ID
                        class_id = int(parts[0])
                        if class_id < 0 or class_id > 5:
                            label_issues.append(f'{split}/{label_file}: 类别ID超出范围 - {class_id}')
                            break
                        
                        # 检查坐标
                        coords = list(map(float, parts[1:]))
                        for coord in coords:
                            if coord < 0 or coord > 1:
                                label_issues.append(f'{split}/{label_file}: 坐标超出范围 - {coord}')
                                break
                    
                    valid_labels += 1
                except Exception as e:
                    label_issues.append(f'{split}/{label_file}: 读取错误 - {str(e)}')
    
    results['label_validation']['total_checked'] = total_labels
    results['label_validation']['valid'] = valid_labels
    results['label_validation']['issues'] = label_issues
    
    if label_issues:
        print(f'发现 {len(label_issues)} 个标签问题')
    else:
        print('标签格式检查通过')
    
    # 检查data.yaml配置
    print('\n4. 检查data.yaml配置...')
    
    data_yaml_path = os.path.join(dataset_root, 'data.yaml')
    if os.path.exists(data_yaml_path):
        try:
            with open(data_yaml_path, 'r', encoding='utf-8') as f:
                yaml_content = f.read()
            
            print('data.yaml 存在')
            print('配置内容:')
            print(yaml_content)
            results['dataset_structure']['data_yaml'] = True
        except Exception as e:
            print(f'读取data.yaml错误: {str(e)}')
            results['issues'].append(f'读取data.yaml错误: {str(e)}')
            results['dataset_structure']['data_yaml'] = False
    else:
        print('data.yaml 不存在')
        results['issues'].append('data.yaml 不存在')
        results['dataset_structure']['data_yaml'] = False
    
    # 生成统计信息
    print('\n5. 生成统计信息...')
    
    # 计算数据集比例
    train_size = file_counts.get('train_images', 0)
    test_size = file_counts.get('test_images', 0)
    total_size = train_size + test_size
    
    if total_size > 0:
        train_ratio = (train_size / total_size) * 100
        test_ratio = (test_size / total_size) * 100
        print(f'训练集比例: {train_ratio:.1f}%')
        print(f'测试集比例: {test_ratio:.1f}%')
        
        results['statistics']['train_ratio'] = train_ratio
        results['statistics']['test_ratio'] = test_ratio
    
    # 检查YOLOv5配置
    print('\n6. 检查YOLOv5配置...')
    
    yolov5_dir = os.path.join(dataset_root, 'yolov5')
    if os.path.exists(yolov5_dir):
        print('YOLOv5目录存在')
        results['dataset_structure']['yolov5_dir'] = True
        
        # 检查yolov5/data.yaml
        yolov5_data_yaml = os.path.join(yolov5_dir, 'data.yaml')
        if os.path.exists(yolov5_data_yaml):
            print('YOLOv5 data.yaml 存在')
            results['dataset_structure']['yolov5_data_yaml'] = True
        else:
            print('YOLOv5 data.yaml 不存在')
            results['issues'].append('YOLOv5 data.yaml 不存在')
            results['dataset_structure']['yolov5_data_yaml'] = False
    else:
        print('YOLOv5目录不存在')
        results['issues'].append('YOLOv5目录不存在')
        results['dataset_structure']['yolov5_dir'] = False
    
    # 生成最终报告
    print('\n=== 数据集验证报告 ===')
    
    print('\n1. 目录结构:')
    for name, exists in results['dataset_structure'].items():
        status = '✓' if exists else '✗'
        print(f'{status} {name}: {exists}')
    
    print('\n2. 文件统计:')
    for name, count in file_counts.items():
        print(f'{name}: {count}')
    
    print('\n3. 标签验证:')
    print(f'检查标签文件数: {results["label_validation"]["total_checked"]}')
    print(f'有效标签文件数: {results["label_validation"]["valid"]}')
    print(f'标签问题数: {len(results["label_validation"]["issues"])}')
    
    if results['label_validation']['issues']:
        print('\n标签问题示例:')
        for issue in results['label_validation']['issues'][:5]:  # 只显示前5个问题
            print(f'- {issue}')
    
    print('\n4. 其他问题:')
    if results['issues']:
        for issue in results['issues']:
            print(f'- {issue}')
    else:
        print('✓ 未发现其他问题')
    
    # 生成总结
    print('\n=== 验证总结 ===')
    
    if not results['issues'] and len(results['label_validation']['issues']) == 0:
        print('✓ 数据集验证通过!')
        print('数据集结构完整，标签格式正确，可以开始训练。')
    else:
        print('✗ 数据集验证发现问题')
        print('请解决上述问题后再开始训练。')
    
    return results

if __name__ == '__main__':
    results = validate_dataset()
    
    # 保存验证结果到JSON文件
    with open(os.path.join(dataset_root, 'dataset_validation_result.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print('\n验证结果已保存到 dataset_validation_result.json')
