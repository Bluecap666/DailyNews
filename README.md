# 📰 DailyNews - 全球新闻聚合器

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7%2B-blue?logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/github/stars/bluecap666/DailyNews?color=yellow&logo=github" alt="GitHub stars">
  <img src="https://img.shields.io/github/forks/bluecap666/DailyNews?color=lightblue&logo=github" alt="GitHub forks">
  <img src="https://img.shields.io/github/issues/bluecap666/DailyNews?color=red&logo=github" alt="GitHub issues">
  <img src="https://img.shields.io/github/last-commit/bluecap666/DailyNews?color=purple&logo=github" alt="GitHub last commit">
</p>

<p align="center">
  🚀 自动化全球新闻聚合工具，将多个新闻源的资讯整合成美观易读的HTML页面 📚
</p>

## ✨ 功能特点

- **🌍 多源聚合**: 同时抓取多个国际知名新闻源（BBC、CNN、Reuters等）
- **⚡ 实时更新**: 自动获取最新的新闻资讯
- **📱 响应式界面**: 支持桌面端、平板和移动端浏览
- **📤 数据导出**: 可将新闻内容导出为Markdown格式
- **📊 自动统计**: 显示新闻总数、来源数量及更新时间

## 🖼️ 界面预览

<div align="center">

### 🖥️ 桌面版界面
<img src="./news_pc.png" alt="Desktop View" width="800">

### 📱 移动端界面
<img src="./news_phone.png" alt="Mobile View" width="300">

</div>

## 🔧 技术架构

- **Backend**: 🐍 Python 3 + Requests + Feedparser
- **Frontend**: 🌐 HTML5 + CSS3 + JavaScript
- **Data Format**: 📊 JSON + RSS/XML

## 📰 新闻源列表

- 📺 BBC News
- 📰 CNN
- 🌍 Reuters
- 📰 AP News
- 📰 The Guardian
- 📰 Al Jazeera
- 📰 DW News
- 💻 TechCrunch
- 📻 NPR
- 💼 Bloomberg

## 🛠️ 依赖库

- `requests`: 🌐 HTTP请求处理
- `feedparser`: 📡 RSS/Atom解析
- `html`: 📝 HTML内容清理
- `urllib.parse`: 🔗 URL处理

## 🚀 使用方法

1. **安装依赖**:
   ```bash
   pip install requests feedparser
   ```

2. **运行程序**:
   ```bash
   python news_fetcher.py
   ```

3. **查看结果**:
   - 📄 打开生成的 [news.html](./news.html) 文件查看新闻
   - 💾 或查看 [news.json](./news.json) 获取原始数据

## 📁 输出文件

- `news.html`: 🖥️ 包含新闻的可浏览网页
- `news.json`: 📊 原始新闻数据（JSON格式）

## 📁 项目结构

```
DailyNews/
├── news_fetcher.py     # 🤖 主爬虫脚本
├── news_template.html  # 🎨 HTML模板
├── news_pc.png         # 💻 PC端界面截图
├── news_phone.png      # 📱 手机端界面截图
└── README.md          # 📖 说明文档
```

## ⚠️ 注意事项

- 📋 请遵守各新闻网站的使用条款
- ⏱️ 适当控制抓取频率，避免对目标服务器造成压力
- 🛡️ 如需在生产环境使用，请考虑增加错误处理和重试机制

## 📜 许可证

MIT License © [bluecap666](https://github.com/bluecap666)