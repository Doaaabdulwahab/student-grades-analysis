import numpy as np
import pandas as pd

SUBJECTS = [
    "Python",
    "Artificial Intelligence",
    "Database",
    "Data Structures",
    "Computer Skills",
]

SAMPLE_NAMES = [
    "أحمد محمد", "سارة علي", "خالد حسن", "نور الهدى", "يوسف إبراهيم",
    "مريم سالم", "عمر عبدالله", "هدى محمود", "زياد طارق", "لمى سعيد",
    "مصطفى عادل", "رنا وليد", "كريم حسام", "دينا أشرف", "طارق سامي",
    "فاطمة جمال", "باسل فهد", "سلمى رامي", "إياد نبيل", "جنى هاني",
]

DEPARTMENTS = ["IT", "CS", "AI", "IS"]

def read_float_score(prompt_text):
    """قراءة درجة رقمية بين 0 و 100 بشكل آمن."""
    while True:
        raw = input(prompt_text).strip()
        try:
            val = float(raw)
            if 0.0 <= val <= 100.0:
                return val
            print("  ⚠️ الرجاء إدخال درجة بين 0 و 100.")
        except ValueError:
            print("  ⚠️ إدخال غير صحيح، اكتب رقماً مثال: 85 أو 92.5")

def read_int_in_range(prompt_text, min_val, max_val):
    """قراءة عدد صحيح ضمن مدى محدد بشكل آمن."""
    while True:
        raw = input(prompt_text).strip()
        try:
            val = int(raw)
            if min_val <= val <= max_val:
                return val
            print(f"  ⚠️ الرجاء إدخال رقم بين {min_val} و {max_val}.")
        except ValueError:
            print("  ⚠️ إدخال غير صحيح، اكتب رقماً صحيحاً.")

def input_students_data(num_students=20):
    """القسم الأول: إدخال بيانات 20 طالباً عبر البرنامج."""
    students = []
    auto_fill = False

    for i in range(num_students):
        idx = i + 1
        if auto_fill:
            student_id = f"STU{1000 + idx}"
            name = SAMPLE_NAMES[i % len(SAMPLE_NAMES)]
            gender = "Female" if i % 2 == 1 else "Male"
            age = 19 + (i % 4)
            dept = DEPARTMENTS[i % len(DEPARTMENTS)]
            base = 48.0 + ((i * 7) % 50)
            scores = {
                "Python": min(100.0, round(base + 2.0, 1)),
                "Artificial Intelligence": min(100.0, round(base - 3.0 if base > 10 else base + 5.0, 1)),
                "Database": min(100.0, round(base + 4.0, 1)),
                "Data Structures": min(100.0, round(base - 1.0 if base > 5 else base + 4.0, 1)),
                "Computer Skills": min(100.0, round(base + 6.0, 1)),
            }
            students.append({
                "Student_ID": student_id,
                "Student_Name": name,
                "Gender": gender,
                "Age": age,
                "Department": dept,
                **scores,
            })
            continue

        print(f"\n--- بيانات الطالب رقم ({idx} من {num_students}) ---")
        student_id = input("1. الرقم الجامعي (Student_ID): ").strip()
        if student_id.lower() == "auto":
            auto_fill = True
            print("✅ تم تفعيل التعبئة التلقائية لبقية الطلاب عبر النظام...")
            # إعادة معالجة الطالب الحالي تلقائياً
            student_id = f"STU{1000 + idx}"
            name = SAMPLE_NAMES[i % len(SAMPLE_NAMES)]
            gender = "Female" if i % 2 == 1 else "Male"
            age = 19 + (i % 4)
            dept = DEPARTMENTS[i % len(DEPARTMENTS)]
            base = 48.0 + ((i * 7) % 50)
            scores = {
                "Python": min(100.0, round(base + 2.0, 1)),
                "Artificial Intelligence": min(100.0, round(base - 3.0 if base > 10 else base + 5.0, 1)),
                "Database": min(100.0, round(base + 4.0, 1)),
                "Data Structures": min(100.0, round(base - 1.0 if base > 5 else base + 4.0, 1)),
                "Computer Skills": min(100.0, round(base + 6.0, 1)),
            }
            students.append({
                "Student_ID": student_id,
                "Student_Name": name,
                "Gender": gender,
                "Age": age,
                "Department": dept,
                **scores,
            })
            continue

        if not student_id:
            student_id = f"STU{1000 + idx}"

        name = input("2. اسم الطالب (Student_Name): ").strip()
        if not name:
            name = f"طالب {idx}"

        gender = input("3. الجنس (Gender - Male/Female): ").strip()
        if not gender:
            gender = "Male"

        age = read_int_in_range("4. العمر (Age): ", 15, 60)
        dept = input("5. التخصص (Department - مثال IT/CS/AI): ").strip()
        if not dept:
            dept = "IT"

        row = {
            "Student_ID": student_id,
            "Student_Name": name,
            "Gender": gender,
            "Age": age,
            "Department": dept,
        }
        row["Python"] = read_float_score("6. درجة Python: ")
        row["Artificial Intelligence"] = read_float_score("7. درجة Artificial Intelligence: ")
        row["Database"] = read_float_score("8. درجة Database: ")
        row["Data Structures"] = read_float_score("9. درجة Data Structures: ")
        row["Computer Skills"] = read_float_score("10. درجة Computer Skills: ")

        students.append(row)

    return students

def process_with_numpy(df):
    """القسم الثاني: معالجة البيانات باستخدام NumPy."""
    print("\n" + "=" * 65)
    print("القسم الثاني: معالجة البيانات باستخدام NumPy")
    print("=" * 65)

    # 1. تحويل درجات الطلاب إلى مصفوفة NumPy ثنائية الأبعاد (20 طالب × 5 مواد)
    scores_array = df[SUBJECTS].to_numpy(dtype=float)
    print("\n1. شكل مصفوفة الدرجات (Shape - طلاب × مواد):", scores_array.shape)

    # 2. حساب مجموع درجات كل طالب (على المحور الأفقي axis=1)
    student_totals = np.sum(scores_array, axis=1)
    print("\n2. مجموع درجات كل طالب:")
    for sid, sname, tot in zip(df["Student_ID"], df["Student_Name"], student_totals):
        print(f"   - {sid} | {sname}: المجموع = {tot:.2f}")

    # 3. حساب المتوسط الحسابي لكل طالب
    student_means = np.mean(scores_array, axis=1)
    print("\n3. المتوسط الحسابي لكل طالب:")
    for sid, sname, avg in zip(df["Student_ID"], df["Student_Name"], student_means):
        print(f"   - {sid} | {sname}: المعدل = {avg:.2f}")

    # 4. أعلى درجة في كل مادة (axis=0)
    max_per_subject = np.max(scores_array, axis=0)
    print("\n4. أعلى درجة في كل مادة:")
    for subj, val in zip(SUBJECTS, max_per_subject):
        print(f"   - {subj}: {val:.2f}")

    # 5. أقل درجة في كل مادة
    min_per_subject = np.min(scores_array, axis=0)
    print("\n5. أقل درجة في كل مادة:")
    for subj, val in zip(SUBJECTS, min_per_subject):
        print(f"   - {subj}: {val:.2f}")

    # 6. المتوسط الحسابي لجميع درجات كل مادة
    mean_per_subject = np.mean(scores_array, axis=0)
    print("\n6. المتوسط الحسابي لكل مادة:")
    for subj, val in zip(SUBJECTS, mean_per_subject):
        print(f"   - {subj}: {val:.2f}")

    # 7. الانحراف المعياري لكل مادة
    std_per_subject = np.std(scores_array, axis=0)
    print("\n7. الانحراف المعياري لكل مادة:")
    for subj, val in zip(SUBJECTS, std_per_subject):
        print(f"   - {subj}: {val:.2f}")

    # 8. استخراج الدرجات الأعلى من 90
    above_90_indices = np.argwhere(scores_array > 90)
    print("\n8. الدرجات الأعلى من 90 (حسب الطالب والمادة):")
    if len(above_90_indices) == 0:
        print("   لا توجد درجات أعلى من 90.")
    else:
        for r, c in above_90_indices:
            print(f"   - الطالب: {df.loc[r, 'Student_Name']} ({df.loc[r, 'Student_ID']}) | المادة: {SUBJECTS[c]} | الدرجة: {scores_array[r, c]}")

    # 9. استخراج الدرجات الأقل من 50
    below_50_indices = np.argwhere(scores_array < 50)
    print("\n9. الدرجات الأقل من 50 (حسب الطالب والمادة):")
    if len(below_50_indices) == 0:
        print("   لا توجد درجات أقل من 50.")
    else:
        for r, c in below_50_indices:
            print(f"   - الطالب: {df.loc[r, 'Student_Name']} ({df.loc[r, 'Student_ID']}) | المادة: {SUBJECTS[c]} | الدرجة: {scores_array[r, c]}")

    # 10. ترتيب جميع الدرجات تصاعدياً وتنازلياً
    flattened_scores = scores_array.flatten()
    asc_scores = np.sort(flattened_scores)
    desc_scores = np.sort(flattened_scores)[::-1]
    print("\n10. ترتيب الدرجات:")
    print("   - تصاعدياً (أول 10 قيم):", np.round(asc_scores[:10], 1))
    print("   - تنازلياً (أعلى 10 قيم):", np.round(desc_scores[:10], 1))

    return student_totals, student_means

def analyze_with_pandas(df):
    """القسم الثالث: تحليل البيانات باستخدام Pandas."""
    print("\n" + "=" * 65)
    print("القسم الثالث: تحليل البيانات باستخدام Pandas")
    print("=" * 65)

    # 2. عرض جميع بيانات الطلاب
    print("\n2. جميع بيانات الطلاب:")
    print(df.to_string(index=False))

    # 3. أول 5 طلاب
    print("\n3. أول 5 طلاب (head):")
    print(df.head(5).to_string(index=False))

    # 4. آخر 5 طلاب
    print("\n4. آخر 5 طلاب (tail):")
    print(df.tail(5).to_string(index=False))

    # 5. أسماء الطلاب فقط
    print("\n5. أسماء الطلاب فقط:")
    print(df["Student_Name"].tolist())

    # 6. البحث عن طالب باستخدام رقمه الجامعي
    target_id = df.loc[0, "Student_ID"]
    print(f"\n6. البحث عن الطالب بالرقم الجامعي ({target_id}):")
    found = df[df["Student_ID"] == target_id]
    print(found.to_string(index=False))

    # 7. الطلاب الحاصلون على معدل أكبر من 85
    above_85 = df[df["Average"] > 85]
    print("\n7. الطلاب الحاصلون على معدل أكبر من 85:")
    if above_85.empty:
        print("   لا يوجد طلاب بمعدل أكبر من 85.")
    else:
        print(above_85[["Student_ID", "Student_Name", "Department", "Average"]].to_string(index=False))

    # 8. الطلاب الراسبون (معدل أقل من 50)
    failing = df[df["Average"] < 50]
    print("\n8. الطلاب الراسبون (معدل أقل من 50):")
    if failing.empty:
        print("   لا يوجد طلاب راسبون حسب المعدل العام.")
    else:
        print(failing[["Student_ID", "Student_Name", "Department", "Average"]].to_string(index=False))

    # 9. ترتيب الطلاب تنازلياً حسب المعدل
    sorted_desc = df.sort_values(by="Average", ascending=False)
    print("\n9. ترتيب الطلاب تنازلياً حسب المعدل:")
    print(sorted_desc[["Student_ID", "Student_Name", "Department", "Average"]].to_string(index=False))

    # 10. عدد الطلاب في كل تخصص
    dept_counts = df["Department"].value_counts()
    print("\n10. عدد الطلاب في كل تخصص:")
    print(dept_counts.to_string())

    # 11. متوسط درجات كل مادة
    subj_means = df[SUBJECTS].mean()
    print("\n11. متوسط درجات كل مادة:")
    print(subj_means.round(2).to_string())

    # 12. الطالب صاحب أعلى معدل
    top_student = df.loc[df["Average"].idxmax()]
    print(f"\n12. الطالب صاحب أعلى معدل: {top_student['Student_Name']} ({top_student['Student_ID']}) - المعدل: {top_student['Average']:.2f}")

    # 13. الطالب صاحب أقل معدل
    lowest_student = df.loc[df["Average"].idxmin()]
    print(f"\n13. الطالب صاحب أقل معدل: {lowest_student['Student_Name']} ({lowest_student['Student_ID']}) - المعدل: {lowest_student['Average']:.2f}")

    # 14. الإحصائيات الوصفية describe()
    print("\n14. الإحصائيات الوصفية (describe):")
    print(df[SUBJECTS + ["Total", "Average"]].describe().round(2).to_string())

def generate_reports(df):
    """القسم الرابع: إنشاء التقارير السبعة."""
    print("\n" + "=" * 65)
    print("القسم الرابع: التقارير الأكاديمية")
    print("=" * 65)

    # 1. تقرير شامل
    print("\n[تقرير 1] التقرير الشامل لجميع الطلاب:")
    print(df.to_string(index=False))

    # 2. المتفوقون (معدل 90 فأكثر)
    honors = df[df["Average"] >= 90]
    print("\n[تقرير 2] الطلاب المتفوقون (معدل 90 فأكثر):")
    print("لا يوجد طلاب بمعدل 90 فأكثر." if honors.empty else honors[["Student_ID", "Student_Name", "Average"]].to_string(index=False))

    # 3. الناجحون (معدل 50 فأكثر)
    passed = df[df["Average"] >= 50]
    print("\n[تقرير 3] الطلاب الناجحون (معدل 50 فأكثر):")
    print("لا يوجد طلاب ناجحون." if passed.empty else passed[["Student_ID", "Student_Name", "Average"]].to_string(index=False))

    # 4. الراسبون (معدل أقل من 50)
    failed = df[df["Average"] < 50]
    print("\n[تقرير 4] الطلاب الراسبون (معدل أقل من 50):")
    print("لا يوجد طلاب راسبون." if failed.empty else failed[["Student_ID", "Student_Name", "Average"]].to_string(index=False))

    # 5. ترتيب الطلاب حسب المعدل
    ranked = df.sort_values(by="Average", ascending=False)
    print("\n[تقرير 5] ترتيب الطلاب تنازلياً حسب المعدل:")
    print(ranked[["Student_ID", "Student_Name", "Department", "Average", "Status"]].to_string(index=False))

    # 6. تقرير المواد (أعلى، أقل، متوسط)
    subj_report = pd.DataFrame({
        "Highest": df[SUBJECTS].max(),
        "Lowest": df[SUBJECTS].min(),
        "Mean": df[SUBJECTS].mean().round(2),
    })
    print("\n[تقرير 6] تقرير المواد الدراسية:")
    print(subj_report.to_string())

    # 7. عدد الطلاب في كل تخصص
    dept_report = df["Department"].value_counts().reset_index()
    dept_report.columns = ["Department", "Student_Count"]
    print("\n[تقرير 7] عدد الطلاب في كل تخصص:")
    print(dept_report.to_string(index=False))

    return subj_report, dept_report

def handle_csv_operations(df, subj_report, dept_report):
    """القسم الخامس: التعامل مع ملفات CSV."""
    print("\n" + "=" * 65)
    print("القسم الخامس: التعامل مع ملفات CSV")
    print("=" * 65)

    students_file = "students.csv"
    report_file = "students_report.csv"

    # 1. حفظ جميع بيانات الطلاب في students.csv
    df.to_csv(students_file, index=False, encoding="utf-8-sig")
    print(f"\n1. تم حفظ بيانات الطلاب في '{students_file}'.")

    # 2. قراءة البيانات من الملف باستخدام Pandas
    loaded_df = pd.read_csv(students_file, encoding="utf-8-sig")
    print(f"2. تم قراءة البيانات من '{students_file}'.")

    # 3. عرض البيانات بعد قراءتها
    print("\n3. البيانات بعد قراءتها من الملف:")
    print(loaded_df.head().to_string(index=False))

    # 4. تعديل درجة أحد الطلاب (مثال: تعديل درجة Python لأول طالب إلى 95.0)
    target_student_id = loaded_df.loc[0, "Student_ID"]
    new_python_score = 95.0
    loaded_df.loc[loaded_df["Student_ID"] == target_student_id, "Python"] = new_python_score

    # إعادة حساب المجموع والمعدل والحالة بعد التعديل
    loaded_df["Total"] = loaded_df[SUBJECTS].sum(axis=1)
    loaded_df["Average"] = (loaded_df["Total"] / len(SUBJECTS)).round(2)
    loaded_df["Status"] = np.where(loaded_df["Average"] >= 50, "Pass", "Fail")
    print(f"\n4. تم تعديل درجة Python للطالب ({target_student_id}) إلى {new_python_score} وتحديث المجموع والمعدل.")

    # 5. حفظ التعديلات في الملف مرة أخرى
    loaded_df.to_csv(students_file, index=False, encoding="utf-8-sig")
    print(f"5. تم حفظ التعديلات في '{students_file}' بنجاح.")

    # 6. إنشاء ملف students_report.csv يحتوي على النتائج النهائية
    ranked_final = loaded_df.sort_values(by="Average", ascending=False).copy()
    ranked_final.to_csv(report_file, index=False, encoding="utf-8-sig")
    print(f"6. تم إنشاء ملف التقرير النهائي '{report_file}' بنجاح.")

def main():
    # القسم الأول: إنشاء DataFrame من إدخال 20 طالباً
    students_list = input_students_data(num_students=20)
    df = pd.DataFrame(students_list)

    # القسم الثاني: معالجة الدرجات باستخدام NumPy
    totals, means = process_with_numpy(df)

    # إضافة المجموع والمعدل وحالة النجاح/الرسوب إلى DataFrame
    df["Total"] = np.round(totals, 2)
    df["Average"] = np.round(means, 2)
    df["Status"] = np.where(df["Average"] >= 50, "Pass", "Fail")

    # القسم الثالث: تحليل البيانات باستخدام Pandas
    analyze_with_pandas(df)

    # القسم الرابع: استخراج التقارير
    subj_report, dept_report = generate_reports(df)

    # القسم الخامس: ملفات CSV
    handle_csv_operations(df, subj_report, dept_report)

    print("\n✅ تم تنفيذ جميع أقسام المشروع بنجاح!")

if __name__ == "__main__":
    main()