# 联系人控制器 - 处理联系人相关业务逻辑
from config.database import create_connection
from model.contact import Contact
from sqlite3 import Error

def get_all_contacts():
    """获取所有联系人"""
    contacts = []
    conn = create_connection()
    
    if conn is not None:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM contacts")
            rows = cursor.fetchall()
            
            # 转换为Contact对象列表
            for row in rows:
                contact = Contact(
                    id=row[0],
                    name=row[1],
                    phone=row[2],
                    email=row[3],
                    address=row[4]
                )
                contacts.append(contact.to_dict())
        except Error as e:
            print(f"查询联系人错误: {e}")
        finally:
            conn.close()  # 确保连接关闭
    
    return contacts

def get_contact_by_id(contact_id):
    """通过ID获取单个联系人"""
    conn = create_connection()
    contact = None
    
    if conn is not None:
        try:
            cursor = conn.cursor()
            # 使用参数化查询防止SQL注入
            cursor.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,))
            row = cursor.fetchone()  # 获取单条记录
            
            if row:
                contact = Contact(
                    id=row[0],
                    name=row[1],
                    phone=row[2],
                    email=row[3],
                    address=row[4]
                ).to_dict()
        except Error as e:
            print(f"查询单个联系人错误: {e}")
        finally:
            conn.close()  # 确保连接关闭
    
    return contact

def create_contact(contact_data):
    """创建新联系人"""
    conn = create_connection()
    new_contact = None
    
    if conn is not None:
        try:
            cursor = conn.cursor()
            # 插入新联系人（返回自增ID）
            cursor.execute(
                """INSERT INTO contacts (name, phone, email, address) 
                   VALUES (?, ?, ?, ?)""",
                (contact_data['name'], contact_data['phone'], 
                 contact_data.get('email', ''), contact_data.get('address', ''))
            )
            conn.commit()  # 提交事务
            
            # 获取刚创建的联系人ID
            contact_id = cursor.lastrowid
            new_contact = get_contact_by_id(contact_id)  # 返回完整的新联系人信息
        except Error as e:
            print(f"创建联系人错误: {e}")
            conn.rollback()  # 出错时回滚
        finally:
            conn.close()  # 确保连接关闭
    
    return new_contact

def update_contact(contact_id, contact_data):
    """更新已有联系人"""
    conn = create_connection()
    updated_contact = None
    
    if conn is not None:
        try:
            cursor = conn.cursor()
            # 更新联系人信息
            cursor.execute(
                """UPDATE contacts SET name = ?, phone = ?, email = ?, address = ? 
                   WHERE id = ?""",
                (contact_data['name'], contact_data['phone'], 
                 contact_data.get('email', ''), contact_data.get('address', ''), 
                 contact_id)
            )
            conn.commit()  # 提交事务
            
            # 验证更新结果（查询更新后的联系人）
            updated_contact = get_contact_by_id(contact_id)
        except Error as e:
            print(f"更新联系人错误: {e}")
            conn.rollback()  # 出错时回滚
        finally:
            conn.close()  # 确保连接关闭
    
    return updated_contact

def delete_contact(contact_id):
    """删除联系人"""
    conn = create_connection()
    success = False  # 标记是否删除成功
    
    if conn is not None:
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
            conn.commit()  # 提交事务
            
            # 检查是否有记录被删除（rowcount > 0表示删除成功）
            success = cursor.rowcount > 0
        except Error as e:
            print(f"删除联系人错误: {e}")
            conn.rollback()  # 出错时回滚
        finally:
            conn.close()  # 确保连接关闭
    
    return success