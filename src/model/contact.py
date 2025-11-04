# 联系人数据模型
class Contact:
    """联系人模型，用于封装联系人数据"""
    
    def __init__(self, name, phone, email=None, address=None, id=None):
        """
        初始化联系人对象
        
        :param id: 联系人ID（自动生成）
        :param name: 联系人姓名（必填）
        :param phone: 联系电话（必填）
        :param email: 电子邮箱（可选）
        :param address: 地址（可选）
        """
        self.id = id
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
    
    def to_dict(self):
        """将联系人对象转换为字典（用于JSON序列化）"""
        return {
            'id': self.id,
            'name': self.name,
            'phone': self.phone,
            'email': self.email,
            'address': self.address
        }