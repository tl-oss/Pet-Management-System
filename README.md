# 宠物管理系统

一个完整的宠物店和宠物医院管理系统，包含网页管理员界面，支持管理宠物、客户会员、服务项目、医疗记录以及日常业务流程。

## 技术栈

### 后端
- Python 3.9+
- FastAPI 0.104.1
- SQLAlchemy 2.0.23 (ORM)
- PyMySQL 1.1.0
- JWT 认证 (python-jose)
- bcrypt 密码加密 (passlib)
- Uvicorn 0.24.0 (ASGI服务器)

### 前端
- Vue 2.7.14
- Vue Router 3.6.5
- Vuex 3.6.2 (状态管理)
- Element UI 2.15.13 (UI组件库)
- Axios 1.6.2 (HTTP请求)
- ECharts 5.4.3 (图表)
- Day.js 1.11.10 (日期处理)

### 数据库
- MySQL 8.0+

## 环境要求

- Python 3.9 或更高版本
- Node.js 20.x
- MySQL 8.0+
- pip (Python包管理器)
- VSCode (推荐IDE)

## 快速开始

### 第一步：数据库设置

1. 确保已安装 MySQL 8.0+ 且正在运行
2. 使用 root 用户登录 MySQL（密码：111111）
3. 执行初始化脚本：

```bash
# Windows PowerShell
mysql -u root -p111111 < database\init.sql

# 或者在 MySQL 客户端中执行
source e:/zhuomian/宠物管理系统/database/init.sql
```

脚本会自动创建：
- 数据库：`pet_management`
- 7张数据表
- 示例数据

### 第二步：后端启动

1. 进入后端目录：
```bash
cd backend
```

2. 创建虚拟环境（可选但推荐）：
```bash
python -m venv venv

# Windows PowerShell 激活
venv\Scripts\Activate.ps1

# Windows CMD 激活
venv\Scripts\activate.bat
```

3. 安装依赖：
```bash
pip install -r requirements.txt
```

4. 启动后端服务：
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端将在 `http://localhost:8000` 启动

- API文档地址：`http://localhost:8000/docs`
- 备用文档地址：`http://localhost:8000/redoc`

### 第三步：前端启动

1. 新开一个终端，进入前端目录：
```bash
cd frontend
```

2. 安装依赖：
```bash
npm install
```

3. 启动开发服务器：
```bash
npm run serve
```

前端将在 `http://localhost:8080` 启动

## 默认登录账号

- 用户名：`admin`
- 密码：`123456`

普通员工账号：
- 用户名：`staff`
- 密码：`123456`

## 项目结构

```
宠物管理系统/
├── database/                  # 数据库脚本
│   └── init.sql               # 数据库初始化脚本
├── backend/                   # 后端项目
│   ├── app/
│   │   ├── routers/           # API路由
│   │   │   ├── auth.py        # 认证接口
│   │   │   ├── dashboard.py   # 仪表板接口
│   │   │   ├── employees.py   # 员工管理接口
│   │   │   ├── customers.py   # 客户管理接口
│   │   │   ├── pets.py        # 宠物管理接口
│   │   │   ├── services.py    # 服务项目接口
│   │   │   ├── medical_records.py  # 医疗记录接口
│   │   │   └── orders.py      # 订单管理接口
│   │   ├── __init__.py
│   │   ├── config.py          # 配置文件
│   │   ├── database.py        # 数据库连接
│   │   ├── models.py          # ORM模型
│   │   ├── schemas.py         # Pydantic数据模型
│   │   ├── auth.py            # 认证工具
│   │   └── main.py            # 应用入口
│   └── requirements.txt       # Python依赖
└── frontend/                  # 前端项目
    ├── public/
    ├── src/
    │   ├── api/               # API调用封装
    │   ├── router/            # 路由配置
    │   ├── store/             # Vuex状态管理
    │   ├── styles/            # 全局样式
    │   ├── utils/             # 工具函数
    │   ├── views/             # 页面组件
    │   ├── App.vue
    │   └── main.js
    ├── package.json
    └── vue.config.js
```

## 功能模块

### 1. 仪表板
- 关键数据统计（客户总数、宠物总数、今日订单、今日营收等）
- 快捷操作入口
- 系统信息展示

### 2. 客户管理
- 客户/会员信息CRUD
- 会员等级管理（普通、银卡、金卡、钻石）
- 关键词搜索（姓名、手机号）
- 会员等级筛选

### 3. 宠物管理
- 宠物信息CRUD
- 按物种、主人筛选
- 支持物种：狗、猫、鸟、兔、其他
- 绝育状态标记

### 4. 服务项目
- 服务项目CRUD
- 分类管理（洗浴、美容、寄养、医疗、其他）
- 价格管理
- 启用/禁用状态

### 5. 医疗记录
- 医疗记录CRUD
- 按日期范围、就诊类型筛选
- 选择宠物自动填充主人信息
- 复诊日期提醒（过期红色警告）

### 6. 订单管理
- 订单CRUD
- 动态添加/删除服务项目
- 自动计算金额、优惠、实付
- 订单状态管理
- 订单详情查看

### 7. 员工管理 (仅管理员可见)
- 员工信息CRUD
- 角色权限（管理员/普通员工）
- 账号启用/禁用
- admin账号保护

## 数据库表结构

1. **employees** - 员工表
2. **customers** - 客户/会员表
3. **pets** - 宠物表
4. **services** - 服务项目表
5. **medical_records** - 医疗记录表
6. **orders** - 订单表
7. **order_items** - 订单明细表

## API 接口列表

### 认证
- `POST /api/auth/login` - 登录

### 仪表板
- `GET /api/dashboard/stats` - 获取统计数据

### 员工管理
- `GET /api/employees/` - 获取员工列表（分页、搜索）
- `GET /api/employees/{id}` - 获取员工详情
- `POST /api/employees/` - 创建员工
- `PUT /api/employees/{id}` - 更新员工
- `DELETE /api/employees/{id}` - 删除员工

### 客户管理
- `GET /api/customers/` - 获取客户列表
- `GET /api/customers/{id}` - 获取客户详情
- `POST /api/customers/` - 创建客户
- `PUT /api/customers/{id}` - 更新客户
- `DELETE /api/customers/{id}` - 删除客户

### 宠物管理
- `GET /api/pets/` - 获取宠物列表
- `GET /api/pets/{id}` - 获取宠物详情
- `POST /api/pets/` - 创建宠物
- `PUT /api/pets/{id}` - 更新宠物
- `DELETE /api/pets/{id}` - 删除宠物

### 服务项目
- `GET /api/services/` - 获取服务列表
- `GET /api/services/{id}` - 获取服务详情
- `POST /api/services/` - 创建服务
- `PUT /api/services/{id}` - 更新服务
- `DELETE /api/services/{id}` - 删除服务

### 医疗记录
- `GET /api/medical-records/` - 获取医疗记录列表
- `GET /api/medical-records/{id}` - 获取医疗记录详情
- `POST /api/medical-records/` - 创建医疗记录
- `PUT /api/medical-records/{id}` - 更新医疗记录
- `DELETE /api/medical-records/{id}` - 删除医疗记录

### 订单管理
- `GET /api/orders/` - 获取订单列表
- `GET /api/orders/{id}` - 获取订单详情
- `POST /api/orders/` - 创建订单
- `PUT /api/orders/{id}` - 更新订单
- `DELETE /api/orders/{id}` - 删除订单

## 常见问题

### 1. 数据库连接失败
- 检查MySQL服务是否启动
- 确认root用户密码是否为111111
- 检查端口3306是否被占用

### 2. 后端启动失败
- 确认Python版本 >= 3.9
- 检查所有依赖是否安装成功
- 确认数据库已创建

### 3. 前端启动失败
- 确认Node.js版本为20.x
- 删除node_modules后重新npm install
- 检查端口8080是否被占用

### 4. 登录失败
- 确认数据库已导入示例数据
- 检查用户名密码：admin / 123456
- 查看后端控制台是否有错误信息

## 开发说明

### 后端开发
- 代码热重载：`--reload` 参数已启用，修改代码后自动重启
- 数据库表会自动创建（`Base.metadata.create_all`）
- 密码使用bcrypt加密，在 `app/auth.py` 中处理

### 前端开发
- 代码热重载已启用
- API请求通过代理转发到后端（`/api` -> `http://localhost:8000`）
- Token存储在localStorage和Vuex中

### VSCode 推荐插件
- Python (Microsoft)
- Pylance
- Vetur (Vue 2 支持)
- ESLint
- MySQL

## 生产部署

### 后端部署
```bash
# 安装gunicorn
pip install gunicorn

# 启动
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

### 前端构建
```bash
npm run build
```

构建产物在 `dist` 目录，可部署到Nginx等Web服务器。

## 许可证

MIT License
