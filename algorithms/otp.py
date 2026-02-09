# =========================
# استيراد مكتبات Flask
# =========================

# Blueprint: لتنظيم التطبيق وتقسيم المسارات
# render_template: لعرض صفحات HTML
# request: لاستقبال البيانات من المستخدم
from flask import Blueprint, render_template, request


# =========================
# إنشاء Blueprint
# =========================

# "otp" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/otp" يعني أن الرابط سيكون /otp
otp_bp = Blueprint(
    "otp",
    __name__,
    url_prefix="/otp"
)


# =========================
# تعريف الأبجدية المستخدمة
# =========================

# الأبجدية الإنجليزية فقط (A إلى Z)
# تستخدم لربط كل حرف بقيمته الرقمية
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ======================================================
# دالة تشفير One-Time Pad (OTP)
# ======================================================
def otp_encrypt(plaintext, key):
    """
    تقوم هذه الدالة بتشفير النص باستخدام خوارزمية One-Time Pad

    :param plaintext: النص الأصلي
    :param key: المفتاح السري (نفس طول النص)
    :return: النص المشفر
    """

    # تحويل النص والمفتاح إلى حروف كبيرة
    # وإزالة المسافات
    plaintext = plaintext.upper().replace(" ", "")
    key = key.upper().replace(" ", "")

    # التحقق من أن طول المفتاح يساوي طول النص
    if len(key) != len(plaintext):
        raise ValueError("المفتاح يجب أن يكون بنفس طول النص")

    # متغير لتجميع النص المشفر
    ciphertext = ""

    # تشفير كل حرف باستخدام الحرف المقابل من المفتاح
    for p, k in zip(plaintext, key):

        # التحقق من أن الأحرف إنجليزية فقط
        if p not in ALPHABET or k not in ALPHABET:
            raise ValueError("يسمح فقط بالأحرف الإنجليزية")

        # القيمة الرقمية للحرف الأصلي
        p_val = ALPHABET.index(p)

        # القيمة الرقمية لحرف المفتاح
        k_val = ALPHABET.index(k)

        # معادلة التشفير (جمع modulo 26)
        c_val = (p_val + k_val) % 26

        # تحويل القيمة إلى حرف مشفر
        ciphertext += ALPHABET[c_val]

    # إرجاع النص المشفر
    return ciphertext


# ======================================================
# دالة فك تشفير One-Time Pad (OTP)
# ======================================================
def otp_decrypt(ciphertext, key):
    """
    تقوم هذه الدالة بفك تشفير نص مشفر باستخدام One-Time Pad

    :param ciphertext: النص المشفر
    :param key: المفتاح السري (نفس طول النص)
    :return: النص الأصلي بعد فك التشفير
    """

    # تحويل النص والمفتاح إلى حروف كبيرة
    # وإزالة المسافات
    ciphertext = ciphertext.upper().replace(" ", "")
    key = key.upper().replace(" ", "")

    # التحقق من أن طول المفتاح يساوي طول النص المشفر
    if len(key) != len(ciphertext):
        raise ValueError("المفتاح يجب أن يكون بنفس طول النص")

    # متغير لتجميع النص الأصلي
    plaintext = ""

    # فك تشفير كل حرف باستخدام الحرف المقابل من المفتاح
    for c, k in zip(ciphertext, key):

        # التحقق من أن الأحرف إنجليزية فقط
        if c not in ALPHABET or k not in ALPHABET:
            raise ValueError("يسمح فقط بالأحرف الإنجليزية")

        # القيمة الرقمية للحرف المشفر
        c_val = ALPHABET.index(c)

        # القيمة الرقمية لحرف المفتاح
        k_val = ALPHABET.index(k)

        # معادلة فك التشفير (طرح modulo 26)
        p_val = (c_val - k_val) % 26

        # تحويل القيمة إلى حرف أصلي
        plaintext += ALPHABET[p_val]

    # إرجاع النص الأصلي
    return plaintext


# =========================
# Route صفحة OTP
# =========================
@otp_bp.route("/", methods=["GET", "POST"])
def otp_page():
    """
    هذه الدالة تتحكم في صفحة One-Time Pad
    وتنفذ التشفير أو فك التشفير حسب اختيار المستخدم
    """

    # قيم افتراضية عند تحميل الصفحة
    text = ""      # النص
    key = ""       # المفتاح
    result = ""    # النتيجة
    mode = "encrypt"  # الوضع الافتراضي
    error = ""     # رسالة الخطأ إن وجدت

    # تنفيذ العملية فقط عند إرسال الفورم
    if request.method == "POST":

        # استقبال النص من المستخدم
        text = request.form.get("text", "")

        # استقبال المفتاح
        key = request.form.get("key", "")

        # استقبال نوع العملية (encrypt أو decrypt)
        mode = request.form.get("mode")

        try:
            # تنفيذ التشفير أو فك التشفير
            if mode == "encrypt":
                result = otp_encrypt(text, key)
            else:
                result = otp_decrypt(text, key)

        # معالجة الأخطاء (طول المفتاح أو أحرف غير صالحة)
        except ValueError as e:
            error = str(e)

    # إرسال البيانات إلى صفحة HTML
    return render_template(
        "otp.html",
        text=text,
        key=key,
        mode=mode,
        result=result,
        error=error
    )
