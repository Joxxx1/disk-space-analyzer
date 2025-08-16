import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
import time
from pathlib import Path
import humanize

class DiskAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("磁盘空间分析器 - 专业磁盘管理工具")
        self.root.geometry("1000x700")
        
        # 数据存储
        self.folder_data = []
        self.is_scanning = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # 标题
        title_label = ttk.Label(main_frame, text="磁盘空间分析器", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # 选择文件夹区域
        folder_frame = ttk.LabelFrame(main_frame, text="选择要分析的文件夹", padding="10")
        folder_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        folder_frame.columnconfigure(1, weight=1)
        
        self.folder_var = tk.StringVar()
        self.folder_entry = ttk.Entry(folder_frame, textvariable=self.folder_var, width=50)
        self.folder_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        browse_btn = ttk.Button(folder_frame, text="浏览", command=self.browse_folder)
        browse_btn.grid(row=0, column=1)
        
        # 控制按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=3, pady=(0, 10))
        
        self.scan_btn = ttk.Button(button_frame, text="开始扫描", command=self.start_scan)
        self.scan_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_btn = ttk.Button(button_frame, text="停止扫描", command=self.stop_scan, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.refresh_btn = ttk.Button(button_frame, text="刷新", command=self.refresh_data)
        self.refresh_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # 搜索功能
        search_frame = ttk.Frame(button_frame)
        search_frame.pack(side=tk.LEFT, padx=(20, 0))
        
        ttk.Label(search_frame, text="搜索:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=20)
        self.search_entry.pack(side=tk.LEFT, padx=(5, 5))
        self.search_entry.bind('<KeyRelease>', self.search_items)
        
        self.clear_search_btn = ttk.Button(search_frame, text="清除", command=self.clear_search)
        self.clear_search_btn.pack(side=tk.LEFT)
        
        # 进度条
        self.progress_var = tk.StringVar(value="准备就绪")
        progress_label = ttk.Label(main_frame, textvariable=self.progress_var)
        progress_label.grid(row=3, column=0, columnspan=3, pady=(0, 5))
        
        self.progress_bar = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # 结果表格
        result_frame = ttk.LabelFrame(main_frame, text="扫描结果", padding="10")
        result_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        
        # 创建表格
        columns = ('name', 'size', 'size_bytes', 'type', 'path')
        self.tree = ttk.Treeview(result_frame, columns=columns, show='tree headings', height=20)
        
        # 定义列
        self.tree.heading('#0', text='名称')
        self.tree.heading('name', text='名称')
        self.tree.heading('size', text='大小')
        self.tree.heading('size_bytes', text='字节数')
        self.tree.heading('type', text='类型')
        self.tree.heading('path', text='路径')
        
        # 设置列宽
        self.tree.column('#0', width=300)
        self.tree.column('name', width=200)
        self.tree.column('size', width=100)
        self.tree.column('size_bytes', width=100)
        self.tree.column('type', width=80)
        self.tree.column('path', width=300)
        
        # 隐藏size_bytes列（用于排序）
        self.tree.column('size_bytes', width=0, stretch=False)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 绑定排序事件
        self.tree.heading('size', command=lambda: self.sort_by_size())
        self.tree.heading('name', command=lambda: self.sort_by_name())
        
        # 绑定右键菜单
        self.tree.bind("<Button-3>", self.show_context_menu)
        self.tree.bind("<Double-1>", self.open_item)
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_var.set(folder)
            
    def start_scan(self):
        folder = self.folder_var.get().strip()
        if not folder:
            messagebox.showerror("错误", "请选择要分析的文件夹")
            return
            
        if not os.path.exists(folder):
            messagebox.showerror("错误", "选择的文件夹不存在")
            return
            
        self.is_scanning = True
        self.folder_data = []
        self.tree.delete(*self.tree.get_children())
        
        self.scan_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.progress_bar.start()
        self.progress_var.set("正在扫描...")
        self.status_var.set("扫描中...")
        
        # 在新线程中执行扫描
        scan_thread = threading.Thread(target=self.scan_folder, args=(folder,))
        scan_thread.daemon = True
        scan_thread.start()
        
    def stop_scan(self):
        self.is_scanning = False
        self.progress_var.set("扫描已停止")
        
    def scan_folder(self, folder_path):
        try:
            total_size = 0
            folder_count = 0
            file_count = 0
            
            # 获取所有文件和文件夹
            all_items = []
            
            for root, dirs, files in os.walk(folder_path):
                if not self.is_scanning:
                    break
                    
                # 更新进度
                self.root.after(0, lambda: self.progress_var.set(f"正在扫描: {root}"))
                
                # 计算文件夹大小
                folder_size = 0
                for file in files:
                    if not self.is_scanning:
                        break
                    try:
                        file_path = os.path.join(root, file)
                        if os.path.exists(file_path):
                            file_size = os.path.getsize(file_path)
                            folder_size += file_size
                            total_size += file_size
                            file_count += 1
                    except (OSError, PermissionError):
                        continue
                
                # 添加文件夹信息
                if folder_size > 0:
                    folder_name = os.path.basename(root)
                    relative_path = os.path.relpath(root, folder_path)
                    
                    item_data = {
                        'name': folder_name,
                        'size': humanize.naturalsize(folder_size),
                        'size_bytes': folder_size,
                        'type': '文件夹',
                        'path': relative_path,
                        'full_path': root
                    }
                    
                    all_items.append(item_data)
                    folder_count += 1
                    
                    # 更新UI
                    self.root.after(0, lambda: self.update_status(folder_count, file_count, total_size))
            
            # 添加大文件信息（超过10MB的文件）
            large_files = []
            for root, dirs, files in os.walk(folder_path):
                if not self.is_scanning:
                    break
                    
                for file in files:
                    if not self.is_scanning:
                        break
                    try:
                        file_path = os.path.join(root, file)
                        if os.path.exists(file_path):
                            file_size = os.path.getsize(file_path)
                            if file_size > 10 * 1024 * 1024:  # 10MB
                                relative_path = os.path.relpath(file_path, folder_path)
                                large_files.append({
                                    'name': file,
                                    'size': humanize.naturalsize(file_size),
                                    'size_bytes': file_size,
                                    'type': '文件',
                                    'path': relative_path,
                                    'full_path': file_path
                                })
                    except (OSError, PermissionError):
                        continue
            
            # 合并所有数据
            self.folder_data = all_items + large_files
            
            # 扫描完成
            self.root.after(0, self.scan_completed)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("错误", f"扫描过程中出现错误: {str(e)}"))
            self.root.after(0, self.scan_completed)
    
    def update_status(self, folder_count, file_count, total_size):
        self.status_var.set(f"已扫描 {folder_count} 个文件夹, {file_count} 个文件, 总计: {humanize.naturalsize(total_size)}")
    
    def scan_completed(self):
        self.is_scanning = False
        self.progress_bar.stop()
        self.progress_var.set("扫描完成")
        
        self.scan_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        
        # 排序并显示结果
        self.sort_by_size()
        
    def sort_by_size(self):
        """按大小排序"""
        self.folder_data.sort(key=lambda x: x['size_bytes'], reverse=True)
        self.refresh_tree()
        
    def sort_by_name(self):
        """按名称排序"""
        self.folder_data.sort(key=lambda x: x['name'].lower())
        self.refresh_tree()
        
    def refresh_tree(self):
        """刷新表格显示"""
        self.tree.delete(*self.tree.get_children())
        
        for item in self.folder_data:
            self.tree.insert('', 'end', 
                           text=item['name'],
                           values=(item['name'], item['size'], item['size_bytes'], 
                                  item['type'], item['path']))
    
    def refresh_data(self):
        """刷新数据"""
        if self.folder_data:
            self.refresh_tree()
        else:
            messagebox.showinfo("提示", "没有数据可刷新，请先进行扫描")
    
    def show_context_menu(self, event):
        """显示右键菜单"""
        item = self.tree.selection()
        if not item:
            return
            
        # 获取选中项的数据
        item_id = item[0]
        values = self.tree.item(item_id, 'values')
        if not values:
            return
            
        # 创建右键菜单
        context_menu = tk.Menu(self.root, tearoff=0)
        context_menu.add_command(label="打开位置", command=lambda: self.open_item_location(item_id))
        context_menu.add_command(label="复制路径", command=lambda: self.copy_path(item_id))
        context_menu.add_separator()
        context_menu.add_command(label="刷新", command=self.refresh_data)
        
        # 显示菜单
        context_menu.tk_popup(event.x_root, event.y_root)
    
    def open_item(self, event):
        """双击打开项目"""
        item = self.tree.selection()
        if item:
            self.open_item_location(item[0])
    
    def open_item_location(self, item_id):
        """打开项目位置"""
        values = self.tree.item(item_id, 'values')
        if not values:
            return
            
        # 获取完整路径
        full_path = None
        for item in self.folder_data:
            if (item['name'] == values[0] and 
                item['size'] == values[1] and 
                item['path'] == values[4]):
                full_path = item.get('full_path')
                break
        
        if full_path and os.path.exists(full_path):
            try:
                if os.path.isdir(full_path):
                    os.startfile(full_path)  # 打开文件夹
                else:
                    os.startfile(os.path.dirname(full_path))  # 打开文件所在文件夹
            except Exception as e:
                messagebox.showerror("错误", f"无法打开位置: {str(e)}")
        else:
            messagebox.showwarning("警告", "文件或文件夹不存在")
    
    def copy_path(self, item_id):
        """复制路径到剪贴板"""
        values = self.tree.item(item_id, 'values')
        if not values:
            return
            
        # 获取完整路径
        full_path = None
        for item in self.folder_data:
            if (item['name'] == values[0] and 
                item['size'] == values[1] and 
                item['path'] == values[4]):
                full_path = item.get('full_path')
                break
        
        if full_path:
            try:
                self.root.clipboard_clear()
                self.root.clipboard_append(full_path)
                self.status_var.set(f"已复制路径: {full_path}")
            except Exception as e:
                messagebox.showerror("错误", f"复制失败: {str(e)}")
        else:
            messagebox.showwarning("警告", "无法获取路径")
    
    def search_items(self, event=None):
        """搜索项目"""
        search_term = self.search_var.get().lower().strip()
        
        if not search_term:
            self.refresh_tree()
            return
        
        # 过滤数据
        filtered_data = []
        for item in self.folder_data:
            if (search_term in item['name'].lower() or 
                search_term in item['path'].lower()):
                filtered_data.append(item)
        
        # 更新显示
        self.tree.delete(*self.tree.get_children())
        for item in filtered_data:
            self.tree.insert('', 'end', 
                           text=item['name'],
                           values=(item['name'], item['size'], item['size_bytes'], 
                                  item['type'], item['path']))
        
        self.status_var.set(f"找到 {len(filtered_data)} 个匹配项")
    
    def clear_search(self):
        """清除搜索"""
        self.search_var.set("")
        self.refresh_tree()
        self.status_var.set("搜索已清除")

def main():
    root = tk.Tk()
    app = DiskAnalyzer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
