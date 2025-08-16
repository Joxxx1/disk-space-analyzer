import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
import time
from pathlib import Path
import humanize
import json
from datetime import datetime

class AdvancedDiskAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("高级磁盘空间分析器 v2.0")
        self.root.geometry("1200x800")
        
        # 数据存储
        self.folder_data = []
        self.is_scanning = False
        self.scan_history = []
        
        # 设置样式
        self.setup_styles()
        self.setup_ui()
        
    def setup_styles(self):
        """设置界面样式"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # 配置表格样式
        style.configure("Treeview", 
                       background="#f0f0f0",
                       foreground="black",
                       rowheight=25,
                       fieldbackground="#f0f0f0")
        style.configure("Treeview.Heading", 
                       background="#e0e0e0",
                       foreground="black",
                       relief="flat")
        
    def setup_ui(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # 标题
        title_frame = ttk.Frame(main_frame)
        title_frame.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        title_frame.columnconfigure(0, weight=1)
        
        title_label = ttk.Label(title_frame, text="高级磁盘空间分析器", 
                               font=("Arial", 18, "bold"), foreground="#2c3e50")
        title_label.grid(row=0, column=0)
        
        subtitle_label = ttk.Label(title_frame, text="智能磁盘空间管理专家 - 让磁盘清理变得简单高效", 
                                  font=("Arial", 10), foreground="#7f8c8d")
        subtitle_label.grid(row=1, column=0, pady=(5, 0))
        
        # 控制面板
        control_frame = ttk.LabelFrame(main_frame, text="控制面板", padding="10")
        control_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        control_frame.columnconfigure(1, weight=1)
        
        # 文件夹选择
        folder_frame = ttk.Frame(control_frame)
        folder_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        folder_frame.columnconfigure(1, weight=1)
        
        ttk.Label(folder_frame, text="目标文件夹:").grid(row=0, column=0, padx=(0, 10))
        self.folder_var = tk.StringVar()
        self.folder_entry = ttk.Entry(folder_frame, textvariable=self.folder_var, width=60)
        self.folder_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        browse_btn = ttk.Button(folder_frame, text="浏览", command=self.browse_folder)
        browse_btn.grid(row=0, column=2)
        
        # 扫描选项
        options_frame = ttk.Frame(control_frame)
        options_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        self.include_files_var = tk.BooleanVar(value=True)
        self.include_files_cb = ttk.Checkbutton(options_frame, text="包含大文件 (>10MB)", 
                                               variable=self.include_files_var)
        self.include_files_cb.grid(row=0, column=0, padx=(0, 20))
        
        self.include_hidden_var = tk.BooleanVar(value=False)
        self.include_hidden_cb = ttk.Checkbutton(options_frame, text="包含隐藏文件", 
                                                variable=self.include_hidden_var)
        self.include_hidden_cb.grid(row=0, column=1, padx=(0, 20))
        
        # 按钮区域
        button_frame = ttk.Frame(control_frame)
        button_frame.grid(row=2, column=0, columnspan=3, pady=(10, 0))
        
        self.scan_btn = ttk.Button(button_frame, text="开始扫描", command=self.start_scan)
        self.scan_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_btn = ttk.Button(button_frame, text="停止扫描", command=self.stop_scan, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.refresh_btn = ttk.Button(button_frame, text="刷新", command=self.refresh_data)
        self.refresh_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.export_btn = ttk.Button(button_frame, text="导出结果", command=self.export_results)
        self.export_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # 搜索功能
        search_frame = ttk.Frame(button_frame)
        search_frame.pack(side=tk.LEFT, padx=(20, 0))
        
        ttk.Label(search_frame, text="搜索:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=25)
        self.search_entry.pack(side=tk.LEFT, padx=(5, 5))
        self.search_entry.bind('<KeyRelease>', self.search_items)
        
        self.clear_search_btn = ttk.Button(search_frame, text="清除", command=self.clear_search)
        self.clear_search_btn.pack(side=tk.LEFT)
        
        # 进度显示
        progress_frame = ttk.Frame(main_frame)
        progress_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        progress_frame.columnconfigure(1, weight=1)
        
        self.progress_var = tk.StringVar(value="准备就绪")
        progress_label = ttk.Label(progress_frame, textvariable=self.progress_var)
        progress_label.grid(row=0, column=0, columnspan=2, pady=(0, 5))
        
        self.progress_bar = ttk.Progressbar(progress_frame, mode='indeterminate')
        self.progress_bar.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        # 统计信息
        stats_frame = ttk.LabelFrame(main_frame, text="统计信息", padding="5")
        stats_frame.grid(row=2, column=2, sticky=(tk.N, tk.S), padx=(10, 0))
        
        self.stats_text = tk.Text(stats_frame, width=30, height=8, font=("Consolas", 9))
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        
        # 结果表格
        result_frame = ttk.LabelFrame(main_frame, text="扫描结果", padding="10")
        result_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        
        # 创建表格
        columns = ('name', 'size', 'size_bytes', 'type', 'path', 'modified')
        self.tree = ttk.Treeview(result_frame, columns=columns, show='tree headings', height=20)
        
        # 定义列
        self.tree.heading('#0', text='名称')
        self.tree.heading('name', text='名称')
        self.tree.heading('size', text='大小')
        self.tree.heading('size_bytes', text='字节数')
        self.tree.heading('type', text='类型')
        self.tree.heading('path', text='路径')
        self.tree.heading('modified', text='修改时间')
        
        # 设置列宽
        self.tree.column('#0', width=250)
        self.tree.column('name', width=150)
        self.tree.column('size', width=100)
        self.tree.column('size_bytes', width=0, stretch=False)
        self.tree.column('type', width=80)
        self.tree.column('path', width=250)
        self.tree.column('modified', width=120)
        
        # 滚动条
        scrollbar_y = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar_x = ttk.Scrollbar(result_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar_y.grid(row=0, column=1, sticky=(tk.N, tk.S))
        scrollbar_x.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # 绑定事件
        self.tree.heading('size', command=lambda: self.sort_by_size())
        self.tree.heading('name', command=lambda: self.sort_by_name())
        self.tree.heading('modified', command=lambda: self.sort_by_modified())
        self.tree.bind("<Button-3>", self.show_context_menu)
        self.tree.bind("<Double-1>", self.open_item)
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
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
        self.stats_text.delete(1.0, tk.END)
        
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
            large_file_count = 0
            
            all_items = []
            
            for root, dirs, files in os.walk(folder_path):
                if not self.is_scanning:
                    break
                    
                # 过滤隐藏文件夹
                if not self.include_hidden_var.get():
                    dirs[:] = [d for d in dirs if not d.startswith('.')]
                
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
                            # 检查隐藏文件
                            if not self.include_hidden_var.get() and file.startswith('.'):
                                continue
                                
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
                    
                    try:
                        mtime = os.path.getmtime(root)
                        modified_time = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M')
                    except:
                        modified_time = "未知"
                    
                    item_data = {
                        'name': folder_name,
                        'size': humanize.naturalsize(folder_size),
                        'size_bytes': folder_size,
                        'type': '文件夹',
                        'path': relative_path,
                        'full_path': root,
                        'modified': modified_time
                    }
                    
                    all_items.append(item_data)
                    folder_count += 1
                    
                    # 更新UI
                    self.root.after(0, lambda: self.update_status(folder_count, file_count, total_size))
            
            # 添加大文件信息
            if self.include_files_var.get():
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
                                if not self.include_hidden_var.get() and file.startswith('.'):
                                    continue
                                    
                                file_size = os.path.getsize(file_path)
                                if file_size > 10 * 1024 * 1024:  # 10MB
                                    relative_path = os.path.relpath(file_path, folder_path)
                                    
                                    try:
                                        mtime = os.path.getmtime(file_path)
                                        modified_time = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M')
                                    except:
                                        modified_time = "未知"
                                    
                                    large_files.append({
                                        'name': file,
                                        'size': humanize.naturalsize(file_size),
                                        'size_bytes': file_size,
                                        'type': '文件',
                                        'path': relative_path,
                                        'full_path': file_path,
                                        'modified': modified_time
                                    })
                                    large_file_count += 1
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
        
        # 更新统计信息
        stats = f"""扫描统计:
        
文件夹数量: {folder_count}
文件数量: {file_count}
总大小: {humanize.naturalsize(total_size)}
平均文件夹大小: {humanize.naturalsize(total_size // max(folder_count, 1)) if folder_count > 0 else '0 B'}
扫描时间: {datetime.now().strftime('%H:%M:%S')}"""
        
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats)
    
    def scan_completed(self):
        self.is_scanning = False
        self.progress_bar.stop()
        self.progress_var.set("扫描完成")
        
        self.scan_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        
        # 排序并显示结果
        self.sort_by_size()
        
        # 保存到历史记录
        self.save_scan_history()
        
    def save_scan_history(self):
        """保存扫描历史"""
        if self.folder_data:
            history_item = {
                'timestamp': datetime.now().isoformat(),
                'folder': self.folder_var.get(),
                'total_items': len(self.folder_data),
                'total_size': sum(item['size_bytes'] for item in self.folder_data)
            }
            self.scan_history.append(history_item)
            
            # 只保留最近10次记录
            if len(self.scan_history) > 10:
                self.scan_history = self.scan_history[-10:]
    
    def sort_by_size(self):
        """按大小排序"""
        self.folder_data.sort(key=lambda x: x['size_bytes'], reverse=True)
        self.refresh_tree()
        
    def sort_by_name(self):
        """按名称排序"""
        self.folder_data.sort(key=lambda x: x['name'].lower())
        self.refresh_tree()
        
    def sort_by_modified(self):
        """按修改时间排序"""
        self.folder_data.sort(key=lambda x: x['modified'], reverse=True)
        self.refresh_tree()
        
    def refresh_tree(self):
        """刷新表格显示"""
        self.tree.delete(*self.tree.get_children())
        
        for item in self.folder_data:
            self.tree.insert('', 'end', 
                           text=item['name'],
                           values=(item['name'], item['size'], item['size_bytes'], 
                                  item['type'], item['path'], item['modified']))
    
    def refresh_data(self):
        """刷新数据"""
        if self.folder_data:
            self.refresh_tree()
        else:
            messagebox.showinfo("提示", "没有数据可刷新，请先进行扫描")
    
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
                                  item['type'], item['path'], item['modified']))
        
        self.status_var.set(f"找到 {len(filtered_data)} 个匹配项")
    
    def clear_search(self):
        """清除搜索"""
        self.search_var.set("")
        self.refresh_tree()
        self.status_var.set("搜索已清除")
    
    def export_results(self):
        """导出结果"""
        if not self.folder_data:
            messagebox.showinfo("提示", "没有数据可导出，请先进行扫描")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                export_data = {
                    'scan_time': datetime.now().isoformat(),
                    'target_folder': self.folder_var.get(),
                    'total_items': len(self.folder_data),
                    'total_size': sum(item['size_bytes'] for item in self.folder_data),
                    'items': self.folder_data
                }
                
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(export_data, f, ensure_ascii=False, indent=2)
                
                messagebox.showinfo("成功", f"结果已导出到: {filename}")
                
            except Exception as e:
                messagebox.showerror("错误", f"导出失败: {str(e)}")
    
    def show_context_menu(self, event):
        """显示右键菜单"""
        item = self.tree.selection()
        if not item:
            return
            
        item_id = item[0]
        values = self.tree.item(item_id, 'values')
        if not values:
            return
            
        context_menu = tk.Menu(self.root, tearoff=0)
        context_menu.add_command(label="打开位置", command=lambda: self.open_item_location(item_id))
        context_menu.add_command(label="复制路径", command=lambda: self.copy_path(item_id))
        context_menu.add_separator()
        context_menu.add_command(label="刷新", command=self.refresh_data)
        context_menu.add_command(label="导出选中项", command=lambda: self.export_selected(item_id))
        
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
                    os.startfile(full_path)
                else:
                    os.startfile(os.path.dirname(full_path))
            except Exception as e:
                messagebox.showerror("错误", f"无法打开位置: {str(e)}")
        else:
            messagebox.showwarning("警告", "文件或文件夹不存在")
    
    def copy_path(self, item_id):
        """复制路径到剪贴板"""
        values = self.tree.item(item_id, 'values')
        if not values:
            return
            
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
    
    def export_selected(self, item_id):
        """导出选中项"""
        values = self.tree.item(item_id, 'values')
        if not values:
            return
            
        selected_item = None
        for item in self.folder_data:
            if (item['name'] == values[0] and 
                item['size'] == values[1] and 
                item['path'] == values[4]):
                selected_item = item
                break
        
        if selected_item:
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            
            if filename:
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(f"名称: {selected_item['name']}\n")
                        f.write(f"大小: {selected_item['size']}\n")
                        f.write(f"类型: {selected_item['type']}\n")
                        f.write(f"路径: {selected_item['path']}\n")
                        f.write(f"完整路径: {selected_item['full_path']}\n")
                        f.write(f"修改时间: {selected_item['modified']}\n")
                    
                    messagebox.showinfo("成功", f"选中项已导出到: {filename}")
                    
                except Exception as e:
                    messagebox.showerror("错误", f"导出失败: {str(e)}")

def main():
    root = tk.Tk()
    app = AdvancedDiskAnalyzer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
