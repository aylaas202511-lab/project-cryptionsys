# =========================
# استيراد مكتبات Flask
# =========================

# Blueprint: لتنظيم التطبيق وتقسيم المسارات
# render_template: لعرض صفحة HTML
# request: لاستقبال البيانات من المستخدم
from flask import Blueprint, render_template, request


# =========================
# إنشاء Blueprint
# =========================

# "autokey" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/autokey" يعني أن الرابط سيكون /autokey
autokey_bp = Blueprint(
    "autokey",
    __name__,
    url_prefix="/autokey"
)


# =========================
# تعريف الأبجدية المستخدمة في التشفير
# =========================

# تستخدم لربط كل حرف بقيمته الرقمية (A=0, B=1, ..., Z=25)
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# =========================
# دالة تشفير Autokey
# =========================
def autokey_encrypt(plaintext, key):
    """
    تقوم هذه الدالة بتشفير النص باستخدام خوارزمية Autokey Cipher

    :param plaintext: النص الأصلي المراد تشفيره
    :param key: المفتاح الابتدائي
    :return: النص المشفر
    """

    # تحويل النص والمفتاح إلى حروف كبيرة
    # وإزالة المسافات من النص
    plaintext = plaintext.upper().replace(" ", "")
    key = key.upper()

    # إنشاء المفتاح الكامل:
    # المفتاح الأصلي + النص الأصلي
    full_key = key + plaintext

    # قص المفتاح ليكون بنفس طول النص
    full_key = full_key[:len(plaintext)]

    # متغير لتجميع النص المشفر
    ciphertext = ""

    # تشفير كل حرف باستخدام حرف من المفتاح الكامل
    for p, k in zip(plaintext, full_key):

        # الحصول على القيمة الرقمية للحرف الأصلي
        p_val = ALPHABET.index(p)

        # الحصول على القيمة الرقمية لحرف المفتاح
        k_val = ALPHABET.index(k)

        # تطبيق معادلة التشفير (جمع modulo 26)
        c_val = (p_val + k_val) % 26

        # تحويل القيمة إلى حرف مشفر وإضافته للنتيجة
        ciphertext += ALPHABET[c_val]

    # إرجاع النص المشفر
    return ciphertext


# =========================
# دالة فك تشفير Autokey
# =========================
def autokey_decrypt(ciphertext, key):
    """
    تقوم هذه الدالة بفك تشفير نص مشفر باستخدام Autokey Cipher

    :param ciphertext: النص المشفر
    :param key: المفتاح الابتدائي
    :return: النص الأصلي بعد فك التشفير
    """

    # تحويل النص والمفتاح إلى حروف كبيرة
    # وإزالة المسافات
    ciphertext = ciphertext.upper().replace(" ", "")
    key = key.upper()

    # متغير لتجميع النص الأصلي بعد فك التشفير
    plaintext = ""

    # المرور على كل حرف مشفر
    for i in range(len(ciphertext)):

        # تحديد حرف المفتاح المستخدم
        # أول حرف يستخدم المفتاح الأصلي
        if i == 0:
            k = key
        else:
            # باقي الحروف تستخدم الحرف السابق من النص الأصلي
            k = plaintext[i - 1]

        # القيمة الرقمية للحرف المشفر
        c_val = ALPHABET.index(ciphertext[i])

        # القيمة الرقمية لحرف المفتاح
        k_val = ALPHABET.index(k)

        # تطبيق معادلة فك التشفير (طرح modulo 26)
        p_val = (c_val - k_val) % 26

        # تحويل القيمة إلى حرف أصلي وإضافته للنص
        plaintext += ALPHABET[p_val]

    # إرجاع النص الأصلي
    return plaintext


# =========================
# Route صفحة Autokey
# =========================
@autokey_bp.route("/", methods=["GET", "POST"])
def autokey_page():
    """
    هذه الدالة تتحكم في صفحة Autokey Cipher
    وتنفذ التشفير أو فك التشفير حسب اختيار المستخدم
    """

    # قيم افتراضية عند تحميل الصفحة
    text = ""      # النص المدخل
    key = ""       # المفتاح
    result = ""    # النتيجة
    mode = "encrypt"  # الوضع الافتراضي (تشفير)

    # تنفيذ العملية فقط عند إرسال الفورم
    if request.method == "POST":

        # استقبال النص من المستخدم
        text = request.form.get("text", "")

        # استقبال المفتاح
        key = request.form.get("key", "")

        # استقبال نوع العملية (encrypt أو decrypt)
        mode = request.form.get("mode")

        # التأكد من أن المفتاح غير فارغ
        if key:
            # تنفيذ التشفير أو فك التشفير
            if mode == "encrypt":
                result = autokey_encrypt(text, key)
            else:
                result = autokey_decrypt(text, key)

    # إرسال البيانات إلى صفحة HTML
    return render_template(
        "autokey.html",
        text=text,
        key=key,
        mode=mode,
        result=result
    )
