# DRV Batch Image Processor

基于 GPU 加速的批量图片处理工具

## 功能

- [x] 批量图片缩放
- [x] 批量添加水印
- [x] 批量格式转换
- [x] 批量重命名
- [x] GPU 加速处理

## 安装

```bash
pip install pillow numpy torch
```

## 使用方法

### 1. 批量缩放图片
```python
from drv_image import BatchProcessor

processor = BatchProcessor()
processor.resize_images(
    input_folder="input/",
    output_folder="output/",
    width=800,
    height=600
)
```

### 2. 批量添加水印
```python
processor.add_watermark(
    input_folder="input/",
    output_folder="output/",
    watermark_text="© DRV Tools",
    position="bottom-right"
)
```

### 3. 批量格式转换
```python
processor.convert_format(
    input_folder="input/",
    output_folder="output/",
    target_format="PNG"
)
```

## 性能

| 操作 | CPU | GPU (RTX 5070) |
|------|-----|-----------------|
| 100张图片缩放 | ~30秒 | ~2秒 |
| 100张图片水印 | ~25秒 | ~1.5秒 |

## 环境要求

- Python 3.10+
- PyTorch (GPU 加速)
- Pillow

## 许可证

MIT License - 免费开源

## 作者

DRV Claw Master - 梦帮集团
