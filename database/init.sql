-- 宠物管理系统数据库初始化脚本
-- MySQL 8.0+
-- 账号: root, 密码: 111111

CREATE DATABASE IF NOT EXISTS pet_management DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE pet_management;

-- 员工表
CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    role VARCHAR(20) NOT NULL DEFAULT 'staff',
    status TINYINT NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 客户/会员表
CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    gender VARCHAR(10),
    birthday DATE,
    address VARCHAR(255),
    email VARCHAR(100),
    member_level VARCHAR(20) DEFAULT '普通',
    points INT DEFAULT 0,
    balance DECIMAL(10,2) DEFAULT 0.00,
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    INDEX idx_phone (phone)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 宠物表
CREATE TABLE IF NOT EXISTS pets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    name VARCHAR(50) NOT NULL,
    species VARCHAR(30) NOT NULL,
    breed VARCHAR(50),
    gender VARCHAR(10),
    birthday DATE,
    weight DECIMAL(5,2),
    color VARCHAR(30),
    sterilized TINYINT DEFAULT 0,
    vaccine_status VARCHAR(50),
    avatar VARCHAR(255),
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE,
    INDEX idx_customer (customer_id),
    INDEX idx_name (name),
    INDEX idx_species (species)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 服务项目表
CREATE TABLE IF NOT EXISTS services (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    duration INT,
    description TEXT,
    status TINYINT NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_category (category),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 医疗记录表
CREATE TABLE IF NOT EXISTS medical_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pet_id INT NOT NULL,
    customer_id INT NOT NULL,
    visit_date DATE NOT NULL,
    visit_type VARCHAR(50) NOT NULL,
    symptoms TEXT,
    diagnosis TEXT,
    treatment TEXT,
    prescription TEXT,
    doctor VARCHAR(50),
    cost DECIMAL(10,2) DEFAULT 0.00,
    next_visit DATE,
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (pet_id) REFERENCES pets(id) ON DELETE CASCADE,
    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE,
    INDEX idx_pet (pet_id),
    INDEX idx_customer (customer_id),
    INDEX idx_visit_date (visit_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 订单表
CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_no VARCHAR(32) NOT NULL UNIQUE,
    customer_id INT,
    pet_id INT,
    total_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    discount DECIMAL(10,2) DEFAULT 0.00,
    actual_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    paid_amount DECIMAL(10,2) DEFAULT 0.00,
    payment_method VARCHAR(30),
    status VARCHAR(20) NOT NULL DEFAULT '待支付',
    employee_id INT,
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE SET NULL,
    FOREIGN KEY (pet_id) REFERENCES pets(id) ON DELETE SET NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE SET NULL,
    INDEX idx_order_no (order_no),
    INDEX idx_customer (customer_id),
    INDEX idx_status (status),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 订单详情表
CREATE TABLE IF NOT EXISTS order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    service_id INT,
    service_name VARCHAR(100) NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    unit_price DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (service_id) REFERENCES services(id) ON DELETE SET NULL,
    INDEX idx_order (order_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 插入初始数据

-- 插入默认管理员账号 (密码: 123456, 已哈希)
INSERT INTO employees (username, password, name, phone, role) VALUES
('admin', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewYGyJqHhqXZ1Hiy', '管理员', '13800138000', 'admin'),
('staff1', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewYGyJqHhqXZ1Hiy', '张员工', '13800138001', 'staff');

-- 插入示例客户数据
INSERT INTO customers (name, phone, gender, member_level, points, address, remark) VALUES
('张三', '13900139001', '男', '黄金会员', 2580, '北京市朝阳区XX路XX号', '老客户，经常带宠物来'),
('李四', '13900139002', '女', '普通会员', 800, '北京市海淀区XX路XX号', ''),
('王五', '13900139003', '男', 'VIP会员', 5600, '北京市西城区XX路XX号', '对宠物非常细心');

-- 插入示例宠物数据
INSERT INTO pets (customer_id, name, species, breed, gender, birthday, weight, color, sterilized, vaccine_status, remark) VALUES
(1, '豆豆', '狗', '金毛', '公', '2020-03-15', 28.5, '金色', 1, '已接种全部疫苗', '性格温顺'),
(1, '咪咪', '猫', '英短', '母', '2021-06-20', 4.2, '蓝灰色', 0, '已接种', '比较胆小'),
(2, '旺财', '狗', '拉布拉多', '公', '2019-12-10', 32.0, '黑色', 1, '已接种', '活泼好动'),
(3, '球球', '猫', '布偶', '母', '2022-02-14', 3.8, '双色', 0, '待接种狂犬疫苗', '需要特别关注');

-- 插入服务项目数据
INSERT INTO services (name, category, price, duration, description, status) VALUES
('宠物洗澡', '美容护理', 60.00, 60, '专业洗浴，包含清洁、吹干、梳理', 1),
('宠物美容', '美容护理', 150.00, 120, '根据品种造型修剪', 1),
('体检套餐', '医疗服务', 200.00, 30, '常规体检，包含血常规、生化检查', 1),
('疫苗接种', '医疗服务', 80.00, 15, '常规疫苗接种', 1),
('驱虫服务', '医疗服务', 50.00, 10, '体内外驱虫', 1),
('宠物寄养', '寄养服务', 80.00, NULL, '每日寄养费用，提供饮食和遛弯', 1),
('指甲修剪', '美容护理', 30.00, 15, '指甲修剪和打磨', 1),
('耳道清洁', '美容护理', 40.00, 20, '专业耳道清洁护理', 1),
('X光检查', '医疗服务', 150.00, 20, 'X光拍片检查', 1),
('手术服务', '医疗服务', 500.00, NULL, '根据具体手术定价', 1);

-- 插入示例医疗记录
INSERT INTO medical_records (pet_id, customer_id, visit_date, visit_type, symptoms, diagnosis, treatment, prescription, doctor, cost, next_visit, remark) VALUES
(1, 1, '2024-01-10', '常规体检', '无异常', '身体健康', '无', '无', '王医生', 200.00, '2024-07-10', '各项指标正常'),
(1, 1, '2024-02-15', '疫苗接种', '无', '正常接种', '狂犬疫苗', '无', '李医生', 80.00, '2025-02-15', ''),
(3, 2, '2024-03-20', '疾病诊疗', '食欲不振，呕吐', '肠胃炎', '输液治疗3天', '益生菌、消炎药', '王医生', 450.00, '2024-03-27', '注意饮食清淡'),
(4, 3, '2024-04-05', '体检', '无异常', '建议绝育', '无', '无', '李医生', 200.00, '2024-10-05', '建议6个月后进行绝育手术');

-- 插入示例订单数据
INSERT INTO orders (order_no, customer_id, pet_id, total_amount, discount, actual_amount, paid_amount, payment_method, status, employee_id, remark) VALUES
('ORD202401010001', 1, 1, 210.00, 10.00, 200.00, 200.00, '微信支付', '已完成', 1, '老客户优惠10元'),
('ORD202401150002', 1, 1, 80.00, 0.00, 80.00, 80.00, '支付宝', '已完成', 1, ''),
('ORD202402100003', 2, 3, 210.00, 0.00, 210.00, 210.00, '现金', '已完成', 2, '洗澡+美容套餐'),
('ORD202403010004', 3, NULL, 160.00, 0.00, 160.00, 160.00, '微信支付', '已完成', 1, '购买2次寄养服务'),
('ORD202405100005', 2, 3, 500.00, 20.00, 480.00, 200.00, '微信支付', '进行中', 1, '预交部分费用');

-- 插入订单详情数据
INSERT INTO order_items (order_id, service_id, service_name, quantity, unit_price, subtotal, remark) VALUES
(1, 1, '宠物洗澡', 1, 60.00, 60.00, ''),
(1, 2, '宠物美容', 1, 150.00, 150.00, ''),
(2, 4, '疫苗接种', 1, 80.00, 80.00, ''),
(3, 1, '宠物洗澡', 1, 60.00, 60.00, ''),
(3, 2, '宠物美容', 1, 150.00, 150.00, ''),
(4, 6, '宠物寄养', 2, 80.00, 160.00, '周末寄养'),
(5, 10, '手术服务', 1, 500.00, 500.00, '绝育手术');
