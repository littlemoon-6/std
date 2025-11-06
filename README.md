# IT岗位求职记录系统

一个基于Flask的IT岗位求职记录管理系统，用于记录和管理求职过程中的岗位信息。

## 功能特点

- ✅ 岗位信息的增删改查
- ✅ 按关键词搜索（企业名称、岗位名称、地点）
- ✅ 按状态筛选（未投递、已投递、已面试、已通过、已拒绝）
- ✅ 响应式设计，支持移动端访问
- ✅ 美观的UI界面

## 技术栈

- 后端：Python Flask
- 数据库：SQLite
- 前端：HTML, CSS, JavaScript, Bootstrap 5

## 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/littlemoon-6/std.git
cd std
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行应用

```bash
python app.py
```

### 4. 访问系统

打开浏览器，访问 http://localhost:5000

## 项目结构

```
├── app.py               # 主应用程序文件
├── job_tracker.db       # SQLite数据库文件
├── requirements.txt     # Python依赖包列表
├── README.md            # 项目说明文档
└── templates/           # HTML模板文件
    ├── add_job.html     # 添加岗位页面
    ├── edit_job.html    # 编辑岗位页面
    ├── index.html       # 首页（岗位列表）
    └── job_detail.html  # 岗位详情页面
```

## 使用说明

1. **添加岗位**：点击"添加新岗位"按钮，填写岗位信息
2. **编辑岗位**：点击岗位卡片上的"编辑"按钮
3. **删除岗位**：点击岗位卡片上的"删除"按钮
4. **查看详情**：点击岗位卡片上的"详情"按钮
5. **搜索筛选**：使用页面顶部的搜索框和下拉菜单进行筛选

## 开发人员

崔宝山

## 许可证

MIT