frappe.ui.form.on("Mattress Quality Check", {
    refresh(frm) {
        // 演示：检验结果不合格时，备注框变红提醒
        if (frm.doc.result === "不合格") {
            frm.set_df_property("remarks", "description", "不合格必须写明原因和处理方式");
        }
    },
});
