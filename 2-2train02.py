import os
os.environ['TORCH_USE_CUDA_DSA'] = '1'  
import torch
import gc
from ultralytics import YOLO

gc.collect()
torch.cuda.empty_cache()
if __name__ == '__main__':

    model = YOLO('yolo11m.pt')

    result = model.train(data='data02config.yaml', epochs=100 , device=0)

    model.val()