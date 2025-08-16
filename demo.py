#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
磁盘空间分析器演示脚本
展示程序的主要功能和使用方法
"""

import os
import sys
import time
from pathlib import Path

def create_demo_files():
    """创建演示用的文件和文件夹"""
    print("创建演示文件...")
    
    # 创建演示目录
    demo_dir = Path("demo_folder")
    demo_dir.mkdir(exist_ok=True)
    
    # 创建子文件夹
    subdirs = ["文档", "图片", "视频", "音乐", "下载"]
    for subdir in subdirs:
        (demo_dir / subdir).mkdir(exist_ok=True)
    
    # 创建一些演示文件
    files_to_create = [
        ("文档/报告.txt", "这是一个演示文档文件，包含一些示例内容。" * 1000),
        ("文档/数据.csv", "姓名,年龄,城市\n张三,25,北京\n李四,30,上海\n王五,28,广州\n" * 500),
        ("图片/截图.png", "PNG图片文件内容" * 2000),
        ("视频/演示.mp4", "MP4视频文件内容" * 5000),
        ("音乐/歌曲.mp3", "MP3音频文件内容" * 3000),
        ("下载/软件.exe", "可执行文件内容" * 8000),
    ]
    
    for file_path, content in files_to_create:
        full_path = demo_dir / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    print(f"演示文件已创建在: {demo_dir.absolute()}")
    return demo_dir

def show_demo_info():
    """显示演示信息"""
    print("=" * 60)
    print("          磁盘空间分析器演示")
    print("=" * 60)
    print()
    print("这个演示将展示磁盘空间分析器的主要功能：")
    print()
    print("1. 📁 文件夹扫描和分析")
    print("2. 📊 文件大小统计和排序")
    print("3. 🔍 搜索功能")
    print("4. 📈 多种排序方式")
    print("5. 💾 结果导出功能")
    print("6. 🖱️ 右键菜单和快捷操作")
    print()
    print("程序特点：")
    print("✅ 专业的磁盘空间分析界面和功能")
    print("✅ 支持中文界面")
    print("✅ 多线程扫描，界面不卡顿")
    print("✅ 实时进度显示")
    print("✅ 人性化的文件大小显示")
    print("✅ 支持停止和恢复扫描")
    print("✅ 导出功能（高级版）")
    print()

def show_usage_tips():
    """显示使用技巧"""
    print("=" * 60)
    print("          使用技巧")
    print("=" * 60)
    print()
    print("💡 使用建议：")
    print("• 扫描大文件夹时，建议先关闭其他程序")
    print("• 使用搜索功能可以快速找到特定文件")
    print("• 点击列标题可以按不同方式排序")
    print("• 双击文件/文件夹可以直接打开位置")
    print("• 右键菜单提供更多操作选项")
    print("• 高级版支持导出结果，便于后续分析")
    print()
    print("⚡ 性能优化：")
    print("• 程序使用多线程，扫描时界面保持响应")
    print("• 大文件（>10MB）会单独显示")
    print("• 可以随时停止扫描")
    print("• 扫描结果会按大小自动排序")
    print()

def main():
    """主函数"""
    show_demo_info()
    
    # 询问是否创建演示文件
    response = input("是否创建演示文件？(y/n): ").lower().strip()
    if response in ['y', 'yes', '是']:
        demo_dir = create_demo_files()
        print()
        print(f"🎉 演示文件已创建！")
        print(f"📁 路径: {demo_dir.absolute()}")
        print()
        print("现在可以：")
        print("1. 运行程序: python start_analyzer.py")
        print("2. 选择要运行的版本（基础版或高级版）")
        print("3. 选择刚才创建的演示文件夹进行扫描")
        print()
    
    show_usage_tips()
    
    print("🚀 准备启动程序...")
    print("3秒后自动启动...")
    for i in range(3, 0, -1):
        print(f"倒计时: {i}")
        time.sleep(1)
    
    print("启动程序...")
    try:
        import subprocess
        subprocess.Popen([sys.executable, "start_analyzer.py"])
        print("✅ 程序已启动！")
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        print("请手动运行: python start_analyzer.py")

if __name__ == "__main__":
    main()
