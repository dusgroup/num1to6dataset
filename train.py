from ultralytics import YOLO
import yaml

def train_model():
    data_yaml = 'data.yaml'
    
    print("开始训练模型...")
    
    model = YOLO('yolov8n.pt')
    
    results = model.train(
        data=data_yaml,
        epochs=100,
        imgsz=640,
        batch=16,
        name='num1to6',
        device='cpu'
    )
    
    print("训练完成!")
    print(f"模型保存在: runs/detect/num1to6/weights/")
    
    return results

if __name__ == '__main__':
    train_model()
