#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
磁盘空间分析器启动脚本
让用户选择运行基础版还是高级版
"""

import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import sys
import os

class Launcher:
    def __init__(self, root):
        self.root = root
        self.root.title("磁盘空间分析器启动器")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # 居中显示
        self.center_window()
        
        self.setup_ui()
        
    def center_window(self):
        """将窗口居中显示"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def setup_ui(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = ttk.Label(main_frame, text="磁盘空间分析器", 
                               font=("Arial", 18, "bold"))
        title_label.pack(pady=(0, 20))
        
        subtitle_label = ttk.Label(main_frame, text="请选择要运行的版本", 
                                  font=("Arial", 10))
        subtitle_label.pack(pady=(0, 30))
        
        # 版本选择按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=20)
        
        # 基础版按钮
        basic_btn = ttk.Button(button_frame, text="基础版", 
                              command=self.run_basic, width=20)
        basic_btn.pack(pady=10)
        
        basic_desc = ttk.Label(button_frame, text="简洁高效，一键分析磁盘空间", 
                              font=("Arial", 9), foreground="gray")
        basic_desc.pack()
        
        # 高级版按钮
        advanced_btn = ttk.Button(button_frame, text="高级版", 
                                 command=self.run_advanced, width=20)
        advanced_btn.pack(pady=(20, 10))
        
        advanced_desc = ttk.Label(button_frame, text="专业功能，支持导出和深度分析", 
                                 font=("Arial", 9), foreground="gray")
        advanced_desc.pack()
        
        # 退出按钮
        exit_btn = ttk.Button(main_frame, text="退出", 
                             command=self.root.quit, width=15)
        exit_btn.pack(pady=(30, 0))
        
        # 版本信息
        version_label = ttk.Label(main_frame, text="版本 2.0 | 专业磁盘空间分析工具", 
                                 font=("Arial", 8), foreground="gray")
        version_label.pack(side=tk.BOTTOM, pady=10)
        
    def run_basic(self):
        """运行基础版"""
        try:
            if os.path.exists("disk_analyzer.py"):
                subprocess.Popen([sys.executable, "disk_analyzer.py"])
                self.root.quit()
            else:
                messagebox.showerror("错误", "找不到基础版程序文件 (disk_analyzer.py)")
        except Exception as e:
            messagebox.showerror("错误", f"启动基础版失败: {str(e)}")
    
    def run_advanced(self):
        """运行高级版"""
        try:
            if os.path.exists("disk_analyzer_advanced.py"):
                subprocess.Popen([sys.executable, "disk_analyzer_advanced.py"])
                self.root.quit()
            else:
                messagebox.showerror("错误", "找不到高级版程序文件 (disk_analyzer_advanced.py)")
        except Exception as e:
            messagebox.showerror("错误", f"启动高级版失败: {str(e)}")

def main():
    root = tk.Tk()
    app = Launcher(root)
    root.mainloop()

if __name__ == "__main__":
    main()
