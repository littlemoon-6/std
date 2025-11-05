from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

# SQLite数据库配置
DATABASE = 'job_tracker.db'

# 数据库初始化标志
db_initialized = False

# 创建数据库和表
def setup_database():
    global db_initialized
    if db_initialized:
        return
    
    conn = None
    try:
        # 连接到SQLite数据库
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # 创建岗位表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_name TEXT NOT NULL,
                job_title TEXT NOT NULL,
                salary TEXT,
                requirements TEXT,
                description TEXT,
                location TEXT,
                post_date TEXT,
                contact_info TEXT,
                status TEXT DEFAULT '未投递',
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        db_initialized = True
    except Exception as e:
        print(f"数据库初始化错误: {e}")
    finally:
        if conn:
            conn.close()

# 请求前检查数据库是否初始化
@app.before_request
def ensure_db_initialized():
    setup_database()

# 获取数据库连接
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # 允许通过列名访问数据
    return conn

# 首页 - 岗位列表
@app.route('/')
def index():
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        # 获取所有岗位
        cursor.execute("SELECT * FROM jobs ORDER BY created_at DESC")
        jobs = [dict(row) for row in cursor.fetchall()]
        return render_template('index.html', jobs=jobs, developer="崔宝山")
    finally:
        conn.close()

# 岗位筛选查询
@app.route('/search', methods=['POST'])
def search_jobs():
    search_term = request.form.get('search_term', '').strip()
    filter_status = request.form.get('filter_status', '').strip()
    
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        query = "SELECT * FROM jobs WHERE 1=1"
        params = []
        
        if search_term:
            query += " AND (company_name LIKE ? OR job_title LIKE ? OR location LIKE ?)"
            params.extend(['%' + search_term + '%', '%' + search_term + '%', '%' + search_term + '%'])
        
        if filter_status:
            query += " AND status = ?"
            params.append(filter_status)
        
        query += " ORDER BY created_at DESC"
        cursor.execute(query, params)
        jobs = [dict(row) for row in cursor.fetchall()]
        return render_template('index.html', jobs=jobs, developer="崔宝山", search_term=search_term, filter_status=filter_status)
    finally:
        conn.close()

# 添加岗位页面
@app.route('/add', methods=['GET', 'POST'])
def add_job():
    if request.method == 'POST':
        company_name = request.form['company_name']
        job_title = request.form['job_title']
        salary = request.form['salary']
        requirements = request.form['requirements']
        description = request.form['description']
        location = request.form['location']
        post_date = request.form['post_date']
        contact_info = request.form['contact_info']
        status = request.form['status']
        notes = request.form['notes']
        
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO jobs (company_name, job_title, salary, requirements, description, 
                                location, post_date, contact_info, status, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (company_name, job_title, salary, requirements, description,
                   location, post_date, contact_info, status, notes))
            conn.commit()
            return redirect(url_for('index'))
        finally:
            conn.close()
    
    return render_template('add_job.html', developer="崔宝山")

# 编辑岗位页面
@app.route('/edit/<int:job_id>', methods=['GET', 'POST'])
def edit_job(job_id):
    conn = get_db_connection()
    
    # 获取当前岗位信息
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM jobs WHERE id = ?", (job_id,))
        job_row = cursor.fetchone()
        
        if not job_row:
            return "岗位不存在", 404
        
        job = dict(job_row)
        
        if request.method == 'POST':
            company_name = request.form['company_name']
            job_title = request.form['job_title']
            salary = request.form['salary']
            requirements = request.form['requirements']
            description = request.form['description']
            location = request.form['location']
            post_date = request.form['post_date']
            contact_info = request.form['contact_info']
            status = request.form['status']
            notes = request.form['notes']
            
            cursor.execute("""
                UPDATE jobs SET company_name = ?, job_title = ?, salary = ?, 
                             requirements = ?, description = ?, location = ?,
                             post_date = ?, contact_info = ?, status = ?, notes = ?
                WHERE id = ?
            """, (company_name, job_title, salary, requirements, description,
                   location, post_date, contact_info, status, notes, job_id))
            conn.commit()
            return redirect(url_for('index'))
        
        return render_template('edit_job.html', job=job, developer="崔宝山")
    finally:
        conn.close()

# 删除岗位
@app.route('/delete/<int:job_id>', methods=['POST'])
def delete_job(job_id):
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
        conn.commit()
        return redirect(url_for('index'))
    finally:
        conn.close()

# 获取岗位详情
@app.route('/job/<int:job_id>')
def job_detail(job_id):
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM jobs WHERE id = ?", (job_id,))
        job_row = cursor.fetchone()
        
        if not job_row:
            return "岗位不存在", 404
        
        job = dict(job_row)
        return render_template('job_detail.html', job=job, developer="崔宝山")
    finally:
        conn.close()

if __name__ == '__main__':
    # 确保templates目录存在
    if not os.path.exists('templates'):
        os.makedirs('templates')
    app.run(debug=True, host='0.0.0.0', port=5000)