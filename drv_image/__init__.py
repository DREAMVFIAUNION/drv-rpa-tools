"""
DRV Batch Image Processor - GPU Accelerated
批量图片处理工具 - GPU 加速版
"""
import os
import sys
import time
import torch
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from datetime import datetime

class BatchProcessor:
    """GPU 加速批量图片处理器"""
    
    def __init__(self, use_gpu=True):
        self.use_gpu = use_gpu and torch.cuda.is_available()
        self.device = torch.device('cuda' if self.use_gpu else 'cpu')
        
        print(f"DRV Image Processor initialized")
        print(f"  Device: {self.device}")
        print(f"  GPU: {'RTX 5070' if self.use_gpu else 'CPU'}")
    
    def log(self, message):
        """日志输出"""
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")
    
    def resize_images(self, input_folder, output_folder, width=None, height=None, scale=None):
        """
        批量缩放图片
        
        Args:
            input_folder: 输入文件夹
            output_folder: 输出文件夹
            width: 目标宽度
            height: 目标高度
            scale: 缩放比例 (如 0.5)
        """
        os.makedirs(output_folder, exist_ok=True)
        
        input_path = Path(input_folder)
        images = list(input_path.glob("*.jpg")) + list(input_path.glob("*.png"))
        
        self.log(f"Found {len(images)} images")
        
        if self.use_gpu:
            # GPU 加速处理
            from torchvision import transforms
            
            transform = transforms.Compose([
                transforms.ToTensor(),
            ])
            
            for i, img_path in enumerate(images):
                img = Image.open(img_path).convert('RGB')
                
                if scale:
                    new_size = (int(img.width * scale), int(img.height * scale))
                elif width and height:
                    new_size = (width, height)
                elif width:
                    new_size = (width, int(img.height * width / img.width))
                else:
                    new_size = (int(img.width * height / img.height), height)
                
                # 转换到 GPU 处理
                img_tensor = transform(img).unsqueeze(0).to(self.device)
                
                # 使用插值
                img_resized = torch.nn.functional.interpolate(
                    img_tensor, 
                    size=new_size, 
                    mode='bilinear', 
                    align_corners=False
                )
                
                # 转回 PIL
                img_result = Image.fromRGB(
                    (img_resized.squeeze(0).cpu().permute(1, 2, 0).numpy() * 255).astype(np.uint8)
                )
                
                # 保存
                output_path = os.path.join(output_folder, img_path.name)
                img_result.save(output_path)
                
                if (i + 1) % 10 == 0:
                    self.log(f"Processed {i+1}/{len(images)}")
            
            self.log(f"Completed! Output: {output_folder}")
        
        else:
            # CPU 处理
            for i, img_path in enumerate(images):
                img = Image.open(img_path)
                
                if scale:
                    new_size = (int(img.width * scale), int(img.height * scale))
                elif width and height:
                    new_size = (width, height)
                elif width:
                    new_size = (width, int(img.height * width / img.width))
                else:
                    new_size = (int(img.width * height / img.height), height)
                
                img_resized = img.resize(new_size, Image.Resampling.LANCZOS)
                
                output_path = os.path.join(output_folder, img_path.name)
                img_resized.save(output_path)
                
                if (i + 1) % 10 == 0:
                    self.log(f"Processed {i+1}/{len(images)}")
            
            self.log(f"Completed! Output: {output_folder}")
    
    def add_watermark(self, input_folder, output_folder, watermark_text, position="bottom-right", font_size=24):
        """批量添加水印"""
        os.makedirs(output_folder, exist_ok=True)
        
        input_path = Path(input_folder)
        images = list(input_path.glob("*.jpg")) + list(input_path.glob("*.png"))
        
        self.log(f"Adding watermark to {len(images)} images...")
        
        for i, img_path in enumerate(images):
            img = Image.open(img_path).convert('RGBA')
            
            # 创建水印层
            watermark_layer = Image.new('RGBA', img.size, (255, 255, 255, 0))
            draw = ImageDraw.Draw(watermark_layer)
            
            try:
                font = ImageFont.truetype("arial.ttf", font_size)
            except:
                font = ImageFont.load_default()
            
            # 计算水印位置
            bbox = draw.textbbox((0, 0), watermark_text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            if position == "bottom-right":
                x = img.width - text_width - 10
                y = img.height - text_height - 10
            elif position == "bottom-left":
                x = 10
                y = img.height - text_height - 10
            elif position == "top-right":
                x = img.width - text_width - 10
                y = 10
            else:
                x, y = 10, 10
            
            # 绘制水印
            draw.text((x, y), watermark_text, fill=(255, 255, 255, 128), font=font)
            
            # 合并
            watermarked = Image.alpha_composite(img, watermark_layer)
            
            # 保存
            output_path = os.path.join(output_folder, img_path.name)
            if watermarked.mode == 'RGBA':
                watermarked = watermarked.convert('RGB')
            watermarked.save(output_path)
            
            if (i + 1) % 10 == 0:
                self.log(f"Processed {i+1}/{len(images)}")
        
        self.log(f"Completed! Output: {output_folder}")
    
    def convert_format(self, input_folder, output_folder, target_format="PNG"):
        """批量格式转换"""
        os.makedirs(output_folder, exist_ok=True)
        
        input_path = Path(input_folder)
        images = list(input_path.glob("*"))
        
        self.log(f"Converting {len(images)} images to {target_format}...")
        
        for i, img_path in enumerate(images):
            try:
                img = Image.open(img_path)
                
                # 构建新文件名
                new_name = img_path.stem + "." + target_format.lower()
                output_path = os.path.join(output_folder, new_name)
                
                # 保存
                if target_format.upper() == "JPEG" and img.mode == "RGBA":
                    img = img.convert("RGB")
                img.save(output_path, target_format)
                
                if (i + 1) % 10 == 0:
                    self.log(f"Processed {i+1}/{len(images)}")
            except Exception as e:
                self.log(f"Error: {img_path.name} - {e}")
        
        self.log(f"Completed! Output: {output_folder}")
    
    def batch_rename(self, input_folder, output_folder, prefix="img_", start=1):
        """批量重命名"""
        os.makedirs(output_folder, exist_ok=True)
        
        input_path = Path(input_folder)
        images = list(input_path.glob("*"))
        
        self.log(f"Renaming {len(images)} files...")
        
        for i, img_path in enumerate(images):
            ext = img_path.suffix
            new_name = f"{prefix}{start + i:04d}{ext}"
            
            import shutil
            shutil.copy(img_path, os.path.join(output_folder, new_name))
        
        self.log(f"Completed! Renamed {len(images)} files")


def demo():
    """演示"""
    print("="*60)
    print("DRV Batch Image Processor - Demo")
    print("="*60)
    
    # 初始化
    processor = BatchProcessor()
    
    # 创建测试图片
    import numpy as np
    test_folder = "test_images"
    os.makedirs(test_folder, exist_ok=True)
    
    print("\nCreating test images...")
    for i in range(10):
        img = Image.fromarray(np.random.randint(0, 255, (800, 600, 3), dtype=np.uint8))
        img.save(os.path.join(test_folder, f"test_{i:02d}.jpg"))
    
    # 测试缩放
    print("\nTesting resize...")
    processor.resize_images(test_folder, "output_resize", width=400)
    
    # 测试水印
    print("\nTesting watermark...")
    processor.add_watermark(test_folder, "output_watermark", "© DRV Tools")
    
    print("\n" + "="*60)
    print("Demo completed!")
    print("="*60)


if __name__ == "__main__":
    demo()
