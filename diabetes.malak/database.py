import os
import sys

# إضافة المجلد الرئيسي للمشروع للوصول إلى database.py الموحد
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from database import save_diagnostic as main_save_diagnostic
from database import get_all_diagnostics as main_get_all_diagnostics

def init_db():
    pass

def save_diagnostic(patient_name: str, department: str, inputs_summary: str, result: str):
    main_save_diagnostic(
        patient_name=patient_name,
        module_name=department,
        inputs_summary=inputs_summary,
        prediction_result=result
    )

def get_all_diagnostics(department: str):
    rows = main_get_all_diagnostics(module_name=department)
    formatted_rows = []
    for r in rows:
        formatted_rows.append({
            "الرقم": r.get("id"),
            "اسم المستفيد": r.get("patient_name"),
            "المعطيات": r.get("inputs_summary"),
            "النتيجة": r.get("prediction_result"),
            "التاريخ": r.get("created_at")
        })
    return formatted_rows