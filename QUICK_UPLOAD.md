# 🚀 快速上传到GitHub

## 方法一：使用自动上传脚本（推荐）

1. **双击运行** `upload_to_github.bat`
2. **按提示输入**：
   - GitHub用户名
   - 邮箱地址
3. **脚本会自动完成**所有上传步骤

## 方法二：手动上传

### 1. 安装Git
- 下载：https://git-scm.com/downloads
- 安装后重启命令行

### 2. 在GitHub创建仓库
- 访问：https://github.com
- 点击 "+" → "New repository"
- 仓库名：`disk-space-analyzer`
- 描述：`智能磁盘空间管理专家 - 让磁盘清理变得简单高效`
- 选择 Public
- 点击 "Create repository"

### 3. 执行上传命令
```bash
# 配置Git用户信息
git config --global user.name "你的GitHub用户名"
git config --global user.email "你的邮箱"

# 初始化仓库
git init
git add .
git commit -m "Initial commit: 磁盘空间分析器 v2.0"

# 添加远程仓库（替换YOUR_USERNAME）
git remote add origin https://github.com/YOUR_USERNAME/disk-space-analyzer.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

## 上传成功后

1. **访问仓库**：https://github.com/你的用户名/disk-space-analyzer
2. **创建Release**：点击 "Releases" → "Create a new release"
3. **添加描述**：在仓库 "About" 部分添加项目描述
4. **分享项目**：复制仓库链接分享给其他人

## 常见问题

**Q: 推送时要求输入密码？**
A: GitHub不再支持密码认证，需要使用个人访问令牌（Personal Access Token）

**Q: 如何创建个人访问令牌？**
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token → 选择权限：repo, workflow
3. 复制令牌，推送时使用令牌作为密码

**Q: 仓库名可以用中文吗？**
A: 建议使用英文，避免编码问题

---
完成上传后，您的磁盘空间分析器就成功开源了！🎉
