
from flask import Flask, request, jsonify
from flask_cors import CORS  # 解决跨域问题
from config.database import init_database  # 正确导入数据库初始化函数
from controller.contact_controller import (  # 正确导入控制器函数
    get_all_contacts,
    get_contact_by_id,
    create_contact,
    update_contact,
    delete_contact
)

# 初始化Flask应用
app = Flask(__name__)

# 配置CORS（解决跨域预检问题）
CORS(app, resources={
    r"/api/*": {
        "origins": "*",  # 允许所有来源（开发环境专用）
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # 包含预检请求方法
        "allow_headers": ["Content-Type", "Authorization"]  # 允许必要的请求头
    }
})

# 初始化数据库（启动时自动创建表）
init_database()

# API路由定义
@app.route('/api/contacts', methods=['GET'])
def api_get_all_contacts():
    """获取所有联系人"""
    contacts = get_all_contacts()
    return jsonify(contacts)

@app.route('/api/contacts/<int:contact_id>', methods=['GET'])
def api_get_single_contact(contact_id):
    """通过ID获取单个联系人"""
    contact = get_contact_by_id(contact_id)
    if contact:
        return jsonify(contact)
    return jsonify({'error': '联系人不存在'}), 404

@app.route('/api/contacts', methods=['POST'])
def api_create_new_contact():
    """创建新联系人"""
    contact_data = request.get_json()
    # 验证必填字段
    if not contact_data or not contact_data.get('name') or not contact_data.get('phone'):
        return jsonify({'error': '姓名和电话为必填项'}), 400
    new_contact = create_contact(contact_data)
    if new_contact:
        return jsonify(new_contact), 201  # 201表示创建成功
    return jsonify({'error': '创建联系人失败'}), 500

@app.route('/api/contacts/<int:contact_id>', methods=['PUT'])
def api_update_existing_contact(contact_id):
    """更新联系人"""
    contact_data = request.get_json()
    if not contact_data or not contact_data.get('name') or not contact_data.get('phone'):
        return jsonify({'error': '姓名和电话为必填项'}), 400
    updated_contact = update_contact(contact_id, contact_data)
    if updated_contact:
        return jsonify(updated_contact)
    return jsonify({'error': '联系人不存在或更新失败'}), 404

@app.route('/api/contacts/<int:contact_id>', methods=['DELETE'])
def api_delete_existing_contact(contact_id):
    """删除联系人"""
    success = delete_contact(contact_id)
    if success:
        return jsonify({'message': '联系人删除成功'}), 200
    return jsonify({'error': '联系人不存在或删除失败'}), 404

# 处理预检请求（确保跨域配置生效）
@app.route('/api/contacts', methods=['OPTIONS'])
@app.route('/api/contacts/<int:contact_id>', methods=['OPTIONS'])
def handle_options():
    return '', 200

# 启动应用
if __name__ == '__main__':
    app.run(debug=True)  # 运行在http://127.0.0.1:5000