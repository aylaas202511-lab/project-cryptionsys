# =========================
# استيراد مكتبات Flask
# =========================

# Blueprint: لتنظيم التطبيق وتقسيم المسارات
# render_template: لعرض صفحات HTML
# request: لاستقبال البيانات من المستخدم
from flask import Blueprint, render_template, request
import math  # لحساب عدد الصفوف عند تقسيم النص في الجدول

# =========================
# إنشاء Blueprint
# =========================

# "transposition" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/transposition" يعني أن الرابط سيكون /transposition
transposition_bp = Blueprint(
    "transposition",
    __name__,
    url_prefix="/transposition"
)

# =========================
# دالة خوارزمية المناقلة عديمة المفتاح
# =========================
def keyless_transposition_cipher(text: str, cols: int, encrypt: bool = True) -> str:
    """
    تشفير وفك تشفير النص باستخدام خوارزمية Transposition عديمة المفتاح.

    التشفير:
        - ملء جدول (Grid) صفاً صفاً.
        - قراءة الجدول عموداً عموداً لإنتاج النص المشفر.

    فك التشفير:
        - ملء الجدول بالنص المشفر عموداً عموداً مع مراعاة الخلايا الفارغة.
        - قراءة الجدول صفاً صفاً لاسترجاع النص الأصلي.

    :param text: النص المراد تشفيره أو فكه.
    :param cols: عدد الأعمدة في الجدول.
    :param encrypt: True للتشفير، False لفك التشفير.
    :return: النص المشفر أو النص الأصلي بعد فك التشفير.
    """

    # إزالة المسافات لضمان توزيع النص في الجدول بشكل صحيح
    text = text.replace(" ", "")

    # إذا كان النص فارغاً، ارجع فارغ
    if not text:
        return ""

    # حساب عدد الصفوف المطلوبة بناءً على طول النص وعدد الأعمدة
    rows = math.ceil(len(text) / cols)

    if encrypt:
        # =========================
        # التشفير
        # =========================

        # إنشاء جدول فارغ بحجم rows x cols
        grid = [['' for _ in range(cols)] for _ in range(rows)]

        # ملء الجدول بالنص: كل صف يحتوي على "cols" حرف
        for i, char in enumerate(text):
            r = i // cols  # رقم الصف
            c = i % cols   # رقم العمود
            grid[r][c] = char

        # استخراج النص المشفر بقراءة الأعمدة عموداً عموداً
        result = ""
        for c in range(cols):
            for r in range(rows):
                if grid[r][c] != '':
                    result += grid[r][c]
        return result

    else:
        # =========================
        # فك التشفير
        # =========================

        # حساب عدد الخلايا الفارغة في الصف الأخير
        num_empty = (rows * cols) - len(text)

        # إنشاء جدول فارغ
        grid = [['' for _ in range(cols)] for _ in range(rows)]

        # ملء الجدول بالنص المشفر عموداً عموداً
        idx = 0
        for c in range(cols):
            for r in range(rows):
                # تخطي الخلايا الفارغة في الصف الأخير
                if r == rows - 1 and c >= cols - num_empty:
                    continue
                if idx < len(text):
                    grid[r][c] = text[idx]
                    idx += 1

        # قراءة النص الأصلي صفاً صفاً
        result = ""
        for r in range(rows):
            for c in range(cols):
                result += grid[r][c]
        return result

# =========================
# Route صفحة Transposition Cipher
# =========================
@transposition_bp.route("/", methods=["GET", "POST"])
def transposition_page():
    """
    هذه الدالة تتحكم في صفحة "مناقلة عديمة المفتاح".
    تعرض الصفحة، وتتعامل مع الفورم لإدخال النص وعدد الأعمدة، وتنفذ التشفير أو فك التشفير.
    """

    # القيم الافتراضية عند تحميل الصفحة لأول مرة
    text = ""       # النص
    cols = 2        # عدد الأعمدة الافتراضي
    mode = "encrypt"  # الوضع الافتراضي
    result = ""     # نتيجة التشفير/الفك
    error = ""      # رسالة الخطأ إن وجدت

    # تنفيذ العملية فقط عند إرسال الفورم (POST)
    if request.method == "POST":
        # استلام النص من المستخدم
        text = request.form.get("text", "")

        try:
            # استلام عدد الأعمدة وتحويله إلى عدد صحيح
            cols = int(request.form.get("cols", 2))

            # استلام نوع العملية: تشفير أو فك تشفير
            mode = request.form.get("mode")

            # التحقق من صحة عدد الأعمدة
            if cols < 1:
                raise ValueError("عدد الأعمدة يجب أن يكون 1 أو أكثر")

            # تنفيذ العملية حسب اختيار المستخدم
            if mode == "encrypt":
                result = keyless_transposition_cipher(text, cols, encrypt=True)
            else:
                result = keyless_transposition_cipher(text, cols, encrypt=False)

        except ValueError as e:
            # معالجة أي خطأ في الإدخال (مثل إدخال أعمدة غير رقمية)
            error = "خطأ في الإدخال: تأكد من أن عدد الأعمدة رقم صحيح."

    # إرسال المتغيرات إلى صفحة HTML لعرضها
    return render_template(
        "transposition.html",
        text=text,
        cols=cols,
        mode=mode,
        result=result,
        error=error
    )
