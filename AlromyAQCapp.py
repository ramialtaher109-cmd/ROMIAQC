import pandas as pd
import streamlit as st

# ضبط إعدادات الصفحة
st.set_page_config(
    page_page_title="نظام إدارة الجودة الشاملة للمعامل", layout="wide"
)

# عنوان التطبيق
st.title("🧪 نظام إدارة الجودة الشاملة في المعامل الطبية (TQM)")
st.caption(
    "وفق عناصر النظام الأساسية الـ 12 للجودة (Quality System Essentials)"
)

# القائمة الجانبية للتنقل بين الأقسام الـ 12
sections = [
    "1. الكوادر والموظفون (Personnel)",
    "2. التنظيم والإدارة (Organization)",
    "3. الأجهزة والمعدات (Equipment)",
    "4. الشراء والمخزون (Purchasing & Inventory)",
    "5. ضبط العمليات (Process Control)",
    "6. إدارة المعلومات (Information Management)",
    "7. الوثائق والسجلات (Documents & Records)",
    "8. إدارة الحوادث والحيود (Occurrence Management)",
    "9. التقييم والمراجعة (Assessment)",
    "10. التحسين المستمر (Process Improvement)",
    "11. خدمة العملاء (Customer Service)",
    "12. السلامة والمرافق (Facilities & Safety)",
]

selected_section = st.sidebar.radio("اختر قسم الجودة:", sections)

# --- القسم الأول: الكوادر والموظفون ---
if "1. الكوادر والموظفون" in selected_section:
    st.header("👨‍⚕️ قسم الكوادر والموظفون")
    st.write("إدارة بيانات الموظفين وتحديد الأدوار والصلاحيات عبر القوائم:")

    # الخيارات المتاحة للقوائم المنسدلة
    roles_options = [
        "مدير المعمل",
        "مسؤول الجودة",
        "أخصائي تحاليل",
        "فني معمل",
        "مستلم العينات",
    ]
    access_options = [
        "صلاحية كاملة (Full Control)",
        "إدخال واعتماد النتائج",
        "إدخال البيانات فقط",
        "قراءة فقط (Read-Only)",
    ]
    status_options = ["نشط", "في إجازة", "تدريب"]

    # البيانات الأولية للجدول
    initial_data = pd.DataFrame(
        [
            {
                "اسم الموظف": "د. أحمد محمود",
                "المسمى الوظيفي": "مدير المعمل",
                "الصلاحيات": "صلاحية كاملة (Full Control)",
                "الحالة": "نشط",
            },
            {
                "اسم الموظف": "سارة علي",
                "المسمى الوظيفي": "مسؤول الجودة",
                "الصلاحيات": "صلاحية كاملة (Full Control)",
                "الحالة": "نشط",
            },
            {
                "اسم الموظف": "محمد عمر",
                "المسمى الوظيفي": "أخصائي تحاليل",
                "الصلاحيات": "إدخال واعتماد النتائج",
                "الحالة": "نشط",
            },
        ]
    )

    # عرض الجدول القابل للتعديل مع قوائم منسدلة
    edited_df = st.data_editor(
        initial_data,
        num_rows="dynamic",  # السماح بإضافة صفوف جديدة
        column_config={
            "اسم الموظف": st.column_config.TextColumn("اسم الموظف", required=True),
            "المسمى الوظيفي": st.column_config.SelectboxColumn(
                "الدور / المسمى الوظيفي", options=roles_options, required=True
            ),
            "الصلاحيات": st.column_config.SelectboxColumn(
                "مستوى الصلاحية", options=access_options, required=True
            ),
            "الحالة": st.column_config.SelectboxColumn(
                "حالة الموظف", options=status_options, required=True
            ),
        },
        use_container_width=True,
    )

    if st.button("حفظ التغيرات"):
        st.success("تم حفظ بيانات الكوادر والصلاحيات بنجاح!")

# --- بقية الأقسام الـ 12 ---
else:
    st.header(selected_section)
    st.info(
        f"شاشة إدارة **{selected_section}**. يمكنك إضافة النماذج والجداول الخاصة بهذا القسم هنا."
    )
