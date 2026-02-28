#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
大数据测试文件生成器
生成10万行CSV数据用于性能测试和min/max验证
"""

import csv
import random
import argparse
from datetime import datetime, timedelta
import os

# 测试数据池
first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
               "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
               "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
               "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley"]

last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
              "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas",
              "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White",
              "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young"]

departments = ["Engineering", "Sales", "Marketing", "HR", "Finance", "Operations", "IT", "Customer Service",
               "Product Management", "Legal", "Research", "Quality Assurance", "Supply Chain", "Business Development"]

cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego",
          "Dallas", "San Jose", "Austin", "Jacksonville", "Fort Worth", "Columbus", "Charlotte", "San Francisco"]

def generate_random_name():
    """生成随机姓名"""
    first = random.choice(first_names)
    last = random.choice(last_names)
    return f"{first} {last}"

def generate_random_department():
    """生成随机部门"""
    return random.choice(departments)

def generate_random_city():
    """生成随机城市"""
    return random.choice(cities)

def generate_random_date(start_year=2015, end_year=2023):
    """生成随机日期"""
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    random_date = start + timedelta(days=random_days)
    return random_date.strftime("%Y-%m-%d")

def generate_random_email(name):
    """生成随机邮箱"""
    domains = ["gmail.com", "yahoo.com", "outlook.com", "company.com", "mail.com"]
    domain = random.choice(domains)
    
    # 将姓名转换为邮箱格式
    name_parts = name.lower().replace(" ", ".")
    return f"{name_parts}@{domain}"

def generate_data_row(id):
    """生成单行数据"""
    name = generate_random_name()
    age = random.randint(22, 65)
    salary = round(random.uniform(3000.0, 15000.0), 2)
    department = generate_random_department()
    city = generate_random_city()
    join_date = generate_random_date()
    performance_score = round(random.uniform(70.0, 100.0), 1)
    email = generate_random_email(name)
    projects_completed = random.randint(0, 50)
    bonus = round(salary * random.uniform(0.05, 0.20), 2)
    
    return [
        id,
        name,
        age,
        salary,
        department,
        city,
        join_date,
        performance_score,
        email,
        projects_completed,
        bonus
    ]

def generate_large_file(filename, row_count):
    """生成大数据文件"""
    print(f"生成 {row_count} 行数据到 {filename}...")
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # 写入表头
        writer.writerow([
            'ID', 'Name', 'Age', 'Salary', 'Department', 'City', 
            'JoinDate', 'PerformanceScore', 'Email', 'ProjectsCompleted', 'Bonus'
        ])
        
        # 写入数据行
        for i in range(1, row_count + 1):
            writer.writerow(generate_data_row(i))
            
            # 显示进度
            if i % 10000 == 0:
                print(f"已生成: {i} / {row_count} 行")
    
    print("文件生成完成!")
    
    # 验证min/max值
    print("\n预期的min/max值:")
    print("- Age: min=22, max=65")
    print("- Salary: min~3000.00, max~15000.00")
    print("- PerformanceScore: min~70.0, max~100.0")
    print("- ProjectsCompleted: min=0, max=50")

def main():
    parser = argparse.ArgumentParser(description='生成大数据CSV测试文件')
    parser.add_argument('filename', nargs='?', default='test_large_data_100k.csv', 
                       help='输出文件名 (默认: test_large_data_100k.csv)')
    parser.add_argument('row_count', nargs='?', type=int, default=100000,
                       help='生成行数 (默认: 100000)')
    
    args = parser.parse_args()
    
    # 确保目录存在
    os.makedirs(os.path.dirname(args.filename) or '.', exist_ok=True)
    
    # 生成文件
    start_time = datetime.now()
    generate_large_file(args.filename, args.row_count)
    end_time = datetime.now()
    
    duration = end_time - start_time
    file_size = os.path.getsize(args.filename)
    
    print(f"\n✅ 大数据文件生成成功!")
    print(f"文件: {args.filename}")
    print(f"大小: {file_size / (1024*1024):.2f} MB")
    print(f"行数: {args.row_count:,}")
    print(f"耗时: {duration.total_seconds():.2f} 秒")

if __name__ == "__main__":
    main()
