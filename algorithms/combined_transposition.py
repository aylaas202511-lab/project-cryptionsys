# =========================
# استيراد مكتبات Flask
# =========================

# Blueprint: لتنظيم التطبيق وتقسيم المسارات
# render_template: لعرض صفحات HTML
# request: لاستقبال البيانات من المستخدم
from flask import Blueprint, render_template, request
import math

# =========================
# إنشاء Blueprint
# =========================

# "combined_transposition" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/combined-transposition" يعني أن الرابط سيكون /combined-transposition
combined_transposition_bp = Blueprint(
    "combined_transposition",
    __name__,
    url_prefix="/combined-transposition"
)

# =========================
# دالة خوارزمية المناقلة المدمجة
# =========================
def combined_cipher_logic(text, key_str, encrypt=True):
    """
    تشفير وفك تشفير النص باستخدام دمج المناقلة (Transposition) مع مفتاح محدد.

    التشفير:
        1. كتابة النص في جدول (سطراً بسطر) حسب عدد أعمدة المفتاح.
        2. مناقلة الأعمدة وفق ترتيب المفتاح.
        3. قراءة النص عموداً بعمود لإنتاج النص المشفر.

    فك التشفير:
        1. ملء الجدول بالنص المشفر عموداً بعمود.
        2. إعادة ترتيب الأعمدة لموضعها الأصلي.
        3. قراءة النص الناتج سطراً بسطر لاسترجاع النص الأصلي.

    :param text: النص المراد تشفيره أو فكه
    :param key_str: المفتاح كنص (مثال: "3142")
    :param encrypt: True للتشفير، False لفك التشفير
    :return: النص المشفر أو النص الأصلي، أو رسالة خطأ
    """

    try:
        # تحويل المفتاح النصي (مثل "3142") إلى قائمة أرقام تبدأ من الصفر
        key = [int(d) - 1 for d in key_str]
        num_cols = len(key)
    except ValueError:
        return "خطأ: المفتاح يجب أن يكون أرقاماً فقط."

    if encrypt:
        # -------------------------
        # التشفير
        # -------------------------

        # 1. إنشاء جدول للنص (عدد الصفوف = ceil(len(text)/num_cols))
        num_rows = math.ceil(len(text) / num_cols)

        # 2. ملء النص بحروف حشو 'z' إذا لم يكمل الجدول تماماً
        text = text.ljust(num_rows * num_cols, 'z')

        # 3. بناء الجدول كسلسلة من القوائم
        grid = []
        for r in range(num_rows):
            grid.append(list(text[r * num_cols : (r + 1) * num_cols]))

        # 4. مناقلة الأعمدة بناءً على المفتاح
        new_grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
        for r in range(num_rows):
            for c in range(num_cols):
                new_grid[r][c] = grid[r][key[c]]

        # 5. قراءة النص المشفر عموداً فعمود
        result = ""
        for c in range(num_cols):
            for r in range(num_rows):
                result += new_grid[r][c]

        # إرجاع النص النهائي بأحرف كبيرة
        return result.upper()

    else:
        # -------------------------
        # فك التشفير
        # -------------------------

        num_rows = math.ceil(len(text) / num_cols)

        # 1. ملء الجدول بالنص المشفر عموداً فعمود
        temp_grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
        idx = 0
        for c in range(num_cols):
            for r in range(num_rows):
                if idx < len(text):
                    temp_grid[r][c] = text[idx]
                    idx += 1

        # 2. إعادة ترتيب الأعمدة لموضعها الأصلي
        original_grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
        for r in range(num_rows):
            for c in range(num_cols):
                original_grid[r][key[c]] = temp_grid[r][c]

        # 3. قراءة النص الناتج سطراً بسطر
        result = ""
        for r in range(num_rows):
            result += "".join(original_grid[r])

        # إزالة حروف الحشو وأرجاع النص بأحرف صغيرة
        return result.lower().strip('z')

# =========================
# Route صفحة Combined Transposition
# =========================
@combined_transposition_bp.route("/", methods=["GET", "POST"])
def combined_page():
    """
    هذه الدالة تتحكم في صفحة "المناقلات المدمجة".
    تعرض الصفحة، وتستقبل النص والمفتاح، ثم تنفذ التشفير أو فك التشفير.
    """

    # القيم الافتراضية عند تحميل الصفحة
    result, text, key, mode, error = "", "", "3142", "encrypt", ""

    # تنفيذ العملية عند إرسال الفورم
    if request.method == "POST":
        # استقبال النص والمفتاح من المستخدم
        text = request.form.get("text", "").replace(" ", "")
        key = request.form.get("key", "")
        mode = request.form.get("mode")

        # التحقق من إدخال النص والمفتاح
        if not text or not key:
            error = "يرجى إدخال النص والمفتاح."
        else:
            # تنفيذ التشفير أو فك التشفير
            res = combined_cipher_logic(text, key, encrypt=(mode == "encrypt"))

            # إذا كانت النتيجة رسالة خطأ، نعرضها
            if "خطأ" in res:
                error = res
            else:
                result = res

    # إرسال المتغيرات إلى صفحة HTML
    return render_template(
        "combined_transposition.html",
        text=text,
        key=key,
        mode=mode,
        result=result,
        error=error
    )
