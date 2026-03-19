"""
DRV Image Processor CLI
命令行工具
"""
import argparse
import os
from drv_image import BatchProcessor

def main():
    parser = argparse.ArgumentParser(description='DRV Batch Image Processor')
    parser.add_argument('command', choices=['resize', 'watermark', 'convert', 'rename'],
                       help='Command to execute')
    parser.add_argument('-i', '--input', required=True, help='Input folder')
    parser.add_argument('-o', '--output', required=True, help='Output folder')
    parser.add_argument('--width', type=int, help='Target width')
    parser.add_argument('--height', type=int, help='Target height')
    parser.add_argument('--scale', type=float, help='Scale factor (e.g., 0.5)')
    parser.add_argument('--text', default='© DRV Tools', help='Watermark text')
    parser.add_argument('--position', default='bottom-right', 
                       choices=['top-left', 'top-right', 'bottom-left', 'bottom-right'],
                       help='Watermark position')
    parser.add_argument('--format', default='PNG', help='Target format')
    parser.add_argument('--prefix', default='img_', help='Prefix for rename')
    parser.add_argument('--cpu', action='store_true', help='Use CPU instead of GPU')
    
    args = parser.parse_args()
    
    processor = BatchProcessor(use_gpu=not args.cpu)
    
    if args.command == 'resize':
        processor.resize_images(args.input, args.output, args.width, args.height, args.scale)
    elif args.command == 'watermark':
        processor.add_watermark(args.input, args.output, args.text, args.position)
    elif args.command == 'convert':
        processor.convert_format(args.input, args.output, args.format)
    elif args.command == 'rename':
        processor.batch_rename(args.input, args.output, args.prefix)

if __name__ == "__main__":
    main()
