# GitHub 上传指南

## 🚀 将磁盘空间分析器上传到GitHub

### 步骤1: 准备Git环境

1. **安装Git**（如果还没有安装）
   - 下载地址：https://git-scm.com/downloads
   - 安装完成后重启命令行

2. **配置Git用户信息**
   ```bash
   git config --global user.name "你的GitHub用户名"
   git config --global user.email "你的邮箱"
   ```

### 步骤2: 在GitHub上创建仓库

1. 登录GitHub：https://github.com
2. 点击右上角的 "+" 号，选择 "New repository"
3. 填写仓库信息：
   - **Repository name**: `disk-space-analyzer` 或 `磁盘空间分析器`
   - **Description**: `智能磁盘空间管理专家 - 让磁盘清理变得简单高效`
   - **Visibility**: 选择 Public（公开）或 Private（私有）
   - **不要**勾选 "Add a README file"（我们已经有了）
4. 点击 "Create repository"

### 步骤3: 初始化本地Git仓库

在项目文件夹中打开命令行，执行以下命令：

```bash
# 初始化Git仓库
git init

# 添加所有文件到暂存区
git add .

# 提交第一个版本
git commit -m "Initial commit: 磁盘空间分析器 v2.0

- 基础版：简洁高效的磁盘空间分析工具
- 高级版：专业功能，支持导出和深度分析
- 支持中文界面，多线程扫描
- 实时搜索和排序功能
- 一键启动脚本"

# 添加远程仓库（替换YOUR_USERNAME为你的GitHub用户名）
git remote add origin https://github.com/YOUR_USERNAME/disk-space-analyzer.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

### 步骤4: 设置仓库信息

在GitHub仓库页面：

1. **添加仓库描述**：
   - 点击 "About" 部分
   - 添加描述：`智能磁盘空间管理专家 - 让磁盘清理变得简单高效`

2. **添加标签**：
   - 添加相关标签：`python`, `disk-analyzer`, `gui`, `tkinter`, `disk-cleanup`

3. **设置仓库主题**：
   - 在 "About" 部分添加主题标签

### 步骤5: 创建Release版本

1. 在GitHub仓库页面，点击 "Releases"
2. 点击 "Create a new release"
3. 填写信息：
   - **Tag version**: `v2.0.0`
   - **Release title**: `磁盘空间分析器 v2.0 - 智能磁盘空间管理专家`
   - **Description**:
   ```
   ## 🚀 智能磁盘空间管理专家

   **让磁盘清理变得简单高效！**

   ### ✨ 新功能
   - 基础版：简洁高效，一键分析磁盘空间
   - 高级版：专业功能，支持导出和深度分析
   - 实时搜索和多种排序方式
   - 右键菜单和快捷操作
   - 支持中文界面

   ### 📦 安装使用
   1. 下载并解压文件
   2. 双击 `run.bat` 启动程序
   3. 选择要分析的文件夹开始扫描

   ### 🔧 系统要求
   - Python 3.6+
   - Windows 10/11（推荐）
   ```

4. 上传发布文件（可选）
5. 点击 "Publish release"

### 步骤6: 优化仓库展示

1. **README.md** 已经包含了详细的使用说明
2. **添加截图**（可选）：
   - 在README中添加程序界面截图
   - 创建 `screenshots/` 文件夹存放截图

3. **添加徽章**（可选）：
   ```markdown
   ![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)
   ![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)
   ![License](https://img.shields.io/badge/License-MIT-green.svg)
   ```

### 步骤7: 后续更新

当您对程序进行更新时：

```bash
# 添加修改的文件
git add .

# 提交更改
git commit -m "更新说明：具体描述您做了什么更改"

# 推送到GitHub
git push origin main
```

### 📋 项目文件说明

上传到GitHub的文件包括：
- ✅ `disk_analyzer.py` - 基础版程序
- ✅ `disk_analyzer_advanced.py` - 高级版程序
- ✅ `start_analyzer.py` - 启动器程序
- ✅ `run.bat` - Windows启动脚本
- ✅ `requirements.txt` - Python依赖包
- ✅ `README.md` - 详细使用说明
- ✅ `demo.py` - 演示脚本
- ✅ `.gitignore` - Git忽略文件配置

### 🎯 上传后的好处

1. **版本控制**：跟踪代码变化历史
2. **协作开发**：其他人可以贡献代码
3. **问题反馈**：用户可以通过Issues反馈问题
4. **开源分享**：让更多人使用您的工具
5. **个人展示**：展示您的编程技能

### 🆘 常见问题

**Q: 如果遇到权限错误怎么办？**
A: 确保您有GitHub仓库的写入权限，或者使用SSH密钥认证。

**Q: 如何更新README中的截图？**
A: 将截图文件添加到仓库，然后在README中引用。

**Q: 如何添加更多贡献者？**
A: 在仓库设置中添加协作者，或接受Pull Request。

---

完成这些步骤后，您的磁盘空间分析器就成功上传到GitHub了！🎉
