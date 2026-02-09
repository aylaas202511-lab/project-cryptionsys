# =========================
# استيراد مكتبات Flask
# =========================

# Blueprint: لتنظيم التطبيق وتقسيم المسارات
# render_template: لعرض صفحات HTML
# request: لاستقبال البيانات من المستخدم
from flask import Blueprint, render_template, request

# math غير مستخدم هنا لكن يمكن استخدامه لاحقاً للتوسيع
import math

# =========================
# إنشاء Blueprint
# =========================

# "keyed_transposition" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/keyed-transposition" يعني أن الرابط سيكون /keyed-transposition
keyed_transposition_bp = Blueprint(
    "keyed_transposition",
    __name__,
    url_prefix="/keyed-transposition"
)

# =========================
# دالة خوارزمية المناقلة بمفتاح
# =========================
def keyed_transposition_logic(text, key_str, encrypt=True):
    """
    تشفير وفك تشفير النص باستخدام خوارزمية Transposition مع مفتاح محدد.

    التشفير:
        - تقسيم النص إلى كتل طولها يساوي طول المفتاح.
        - ترتيب الحروف داخل كل كتلة حسب ترتيب المفتاح.

    فك التشفير:
        - عكس ترتيب الحروف داخل كل كتلة لاسترجاع النص الأصلي.

    :param text: النص المراد تشفيره أو فكه
    :param key_str: المفتاح كنص (مثال: "31452")
    :param encrypt: True للتشفير، False لفك التشفير
    :return: النص المشفر أو النص الأصلي، أو رسالة خطأ
    """

    # تحويل المفتاح النصي إلى قائمة أرقام (مع طرح 1 لتحويله لمؤشرات صفرية)
    try:
        key = [int(d) - 1 for d in key_str]
    except ValueError:
        return "خطأ: يجب أن يتكون المفتاح من أرقام فقط."

    block_size = len(key)

    # ملء النص بحروف إضافية (مثل 'z') إذا لم يكن طول النص مضاعفًا لحجم الكتلة
    if len(text) % block_size != 0:
        text += 'z' * (block_size - (len(text) % block_size))

    result = ""

    # معالجة النص على شكل كتل (Blocks) بحجم المفتاح
    for i in range(0, len(text), block_size):
        block = text[i:i + block_size]
        new_block = [""] * block_size

        for j in range(block_size):
            if encrypt:
                # التشفير: الحرف في الموضع المذكور بالمفتاح يوضع في الموضع الحالي
                # مثال: المفتاح [3,1,4,5,2] → الحرف الثالث يوضع أولاً، الرابع يوضع ثانياً...
                new_block[j] = block[key[j]]
            else:
                # فك التشفير: عكس عملية التشفير لاسترجاع النص الأصلي
                new_block[key[j]] = block[j]

        # جمع النص الناتج
        result += "".join(new_block)

    # إرجاع النص النهائي (يمكن جعله كبير الحروف عند التشفير)
    return result.upper() if encrypt else result

# =========================
# Route صفحة Keyed Transposition Cipher
# =========================
@keyed_transposition_bp.route("/", methods=["GET", "POST"])
def keyed_transposition_page():
    """
    هذه الدالة تتحكم في صفحة "مناقلة مزودة بمفتاح".
    تعرض الصفحة، وتتلقى النص والمفتاح، ثم تنفذ التشفير أو فك التشفير.
    """

    # القيم الافتراضية عند تحميل الصفحة لأول مرة
    text = ""             # النص
    key = "31452"         # المفتاح الافتراضي (يمكن تغييره في الفورم)
    mode = "encrypt"      # الوضع الافتراضي
    result = ""           # نتيجة التشفير/الفك
    error = ""            # رسالة الخطأ إن وجدت

    # تنفيذ العملية عند إرسال الفورم
    if request.method == "POST":
        # استقبال النص من المستخدم وإزالة المسافات
        text = request.form.get("text", "").replace(" ", "")

        # استقبال المفتاح
        key = request.form.get("key", "")

        # استقبال نوع العملية: تشفير أو فك تشفير
        mode = request.form.get("mode")

        # التحقق من إدخال النص والمفتاح
        if not text or not key:
            error = "يرجى إدخال النص والمفتاح."
        else:
            # تنفيذ العملية باستخدام الدالة الرئيسية
            res = keyed_transposition_logic(text, key, encrypt=(mode == "encrypt"))

            # إذا كانت النتيجة رسالة خطأ، نعرضها
            if "خطأ" in res:
                error = res
            else:
                result = res

    # إرسال المتغيرات إلى صفحة HTML لعرضها
    return render_template(
        "keyed_transposition.html",
        text=text,
        key=key,
        mode=mode,
        result=result,
        error=error
    )
