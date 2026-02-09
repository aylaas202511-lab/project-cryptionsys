# =========================
# استيراد مكتبات Flask
# =========================

# Blueprint: لتنظيم الروابط وتقسيم التطبيق
# render_template: لعرض صفحات HTML
# request: لاستقبال البيانات القادمة من الفورم
from flask import Blueprint, render_template, request


# =========================
# استيراد خوارزمية DES من مكتبة PyCryptodome
# =========================

# DES: خوارزمية تشفير متماثل (نفس المفتاح للتشفير وفك التشفير)
from Crypto.Cipher import DES


# =========================
# استيراد دوال الحشو Padding
# =========================

# pad: لإضافة حشو للنص قبل التشفير
# unpad: لإزالة الحشو بعد فك التشفير
# (لأن DES يعمل على كتل حجمها 8 بايت)
from Crypto.Util.Padding import pad, unpad


# =========================
# Base64 لتحويل البيانات المشفرة إلى نص
# =========================

# Base64 يستخدم لتحويل البيانات المشفرة (Bytes)
# إلى نص يمكن عرضه ونسخه
import base64


# ======================================================
# إنشاء Blueprint خاص بخوارزمية DES
# ======================================================

# "des" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/des" يعني أن كل الروابط تبدأ بـ /des
des_bp = Blueprint("des", __name__, url_prefix="/des")


# ======================================================
# دالة تشفير النص باستخدام DES
# ======================================================
def des_encrypt(plain_text: str, key: str) -> str:
    """
    تقوم هذه الدالة بتشفير نص عادي باستخدام خوارزمية DES
    :param plain_text: النص المراد تشفيره
    :param key: مفتاح التشفير (8 أحرف)
    :return: النص المشفر بصيغة Base64
    """

    # تحويل المفتاح من نص إلى Bytes
    # لأن DES لا يتعامل مع النصوص مباشرة
    key_bytes = key.encode("utf-8")

    # تحويل النص المراد تشفيره إلى Bytes
    text_bytes = plain_text.encode("utf-8")

    # إنشاء كائن DES باستخدام نمط ECB
    # ECB: أبسط أنماط التشفير
    cipher = DES.new(key_bytes, DES.MODE_ECB)

    # إضافة Padding للنص ليصبح طوله مضاعف لـ 8 بايت
    # ثم تشفير النص
    encrypted_bytes = cipher.encrypt(pad(text_bytes, 8))

    # تحويل الناتج المشفر إلى Base64
    # حتى يكون نصاً قابلاً للعرض والنسخ
    encrypted_base64 = base64.b64encode(encrypted_bytes)

    # إرجاع النص المشفر بعد تحويله إلى String
    return encrypted_base64.decode("utf-8")


# ======================================================
# دالة فك التشفير باستخدام DES
# ======================================================
def des_decrypt(cipher_text: str, key: str) -> str:
    """
    تقوم هذه الدالة بفك تشفير نص مشفر باستخدام DES
    :param cipher_text: النص المشفر (Base64)
    :param key: مفتاح التشفير (8 أحرف)
    :return: النص الأصلي بعد فك التشفير
    """

    # تحويل المفتاح من نص إلى Bytes
    key_bytes = key.encode("utf-8")

    # فك ترميز Base64 للحصول على البيانات المشفرة الأصلية (Bytes)
    encrypted_bytes = base64.b64decode(cipher_text)

    # إنشاء كائن DES بنفس المفتاح ونفس النمط المستخدم في التشفير
    cipher = DES.new(key_bytes, DES.MODE_ECB)

    # فك التشفير ثم إزالة Padding
    decrypted_bytes = unpad(cipher.decrypt(encrypted_bytes), 8)

    # تحويل الناتج من Bytes إلى نص عادي
    return decrypted_bytes.decode("utf-8")


# ======================================================
# Route صفحة DES (واجهة المستخدم)
# ======================================================
@des_bp.route("/", methods=["GET", "POST"])
def des_page():
    """
    هذه الدالة تتحكم في صفحة DES
    وتتعامل مع التشفير وفك التشفير حسب اختيار المستخدم
    """

    # متغيرات افتراضية لمنع الأخطاء عند أول تحميل للصفحة
    result = ""     # نتيجة التشفير أو فك التشفير
    text = ""       # النص المدخل من المستخدم
    key = ""        # المفتاح
    mode = "encrypt"  # الوضع الافتراضي (تشفير)

    # تنفيذ العمليات فقط عند إرسال النموذج (POST)
    if request.method == "POST":

        # استقبال النص من المستخدم
        text = request.form.get("text")

        # استقبال المفتاح من المستخدم
        key = request.form.get("key")

        # استقبال نوع العملية (encrypt أو decrypt)
        mode = request.form.get("mode")

        # التحقق من أن طول المفتاح يساوي 8 أحرف
        # لأن DES لا يقبل إلا مفاتيح بطول 8 بايت
        if len(key) != 8:
            result = "❌ المفتاح يجب أن يكون 8 أحرف بالضبط"
        else:
            try:
                # إذا كانت العملية تشفير
                if mode == "encrypt":
                    result = des_encrypt(text, key)

                # إذا كانت العملية فك تشفير
                elif mode == "decrypt":
                    result = des_decrypt(text, key)

            # معالجة أي خطأ غير متوقع أثناء التنفيذ
            except Exception as e:
                result = f"❌ خطأ: {str(e)}"

    # إرسال البيانات إلى صفحة HTML لعرضها للمستخدم
    return render_template(
        "des.html",
        result=result,
        text=text,
        key=key,
        mode=mode
    )
