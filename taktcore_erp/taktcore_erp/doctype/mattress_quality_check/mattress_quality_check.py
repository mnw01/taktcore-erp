import frappe
from frappe.model.document import Document


class MattressQualityCheck(Document):
    def validate(self):
        # 硬度超出 1-10 范围直接拦下，演示自定义校验
        if self.hardness and not (1 <= self.hardness <= 10):
            frappe.throw("硬度评分必须在 1 到 10 之间")
