# =========================
# استيراد مكتبات Flask
# =========================

# Blueprint: لتقسيم التطبيق إلى أجزاء منظمة
# render_template: لعرض صفحة HTML
# request: لاستقبال البيانات من المستخدم عبر الفورم
from flask import Blueprint, render_template, request


# =========================
# استيراد خوارزمية AES وأدواتها
# =========================

# AES: خوارزمية تشفير متماثل قوية وآمنة
from Crypto.Cipher import AES

# pad: لإضافة حشو قبل التشفير
# unpad: لإزالة الحشو بعد فك التشفير
# (لأن AES يعمل على كتل حجمها 16 بايت)
from Crypto.Util.Padding import pad, unpad


# =========================
# Base64 لتحويل البيانات المشفرة إلى نص
# =========================

# Base64 يستخدم لتحويل البيانات المشفرة (Bytes)
# إلى نص قابل للعرض والنسخ
import base64


# ======================================================
# إنشاء Blueprint خاص بخوارزمية AES
# ======================================================

# "aes" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/aes" يعني أن الرابط سيكون /aes
aes_bp = Blueprint("aes", __name__, url_prefix="/aes")


# ======================================================
# دالة تشفير النص باستخدام AES
# ======================================================
def aes_encrypt(plain_text: str, key: str) -> str:
    """
    تقوم هذه الدالة بتشفير نص عادي باستخدام خوارزمية AES-128
    :param plain_text: النص المراد تشفيره
    :param key: مفتاح التشفير (16 حرفًا)
    :return: النص المشفر بصيغة Base64
    """

    # تحويل المفتاح من نص إلى Bytes
    # لأن AES لا يتعامل مع النصوص مباشرة
    key_bytes = key.encode("utf-8")

    # تحويل النص المراد تشفيره إلى Bytes
    text_bytes = plain_text.encode("utf-8")

    # إنشاء كائن AES باستخدام نمط ECB
    # ECB: نمط بسيط ولكنه غير آمن في التطبيقات الحقيقية
    cipher = AES.new(key_bytes, AES.MODE_ECB)

    # إضافة Padding للنص ليصبح طوله مضاعفًا لحجم الكتلة (16 بايت)
    # ثم تشفير النص
    encrypted_bytes = cipher.encrypt(
        pad(text_bytes, AES.block_size)
    )

    # تحويل الناتج المشفر إلى Base64 ليكون قابلاً للعرض
    return base64.b64encode(encrypted_bytes).decode("utf-8")


# ======================================================
# دالة فك التشفير باستخدام AES
# ======================================================
def aes_decrypt(cipher_text: str, key: str) -> str:
    """
    تقوم هذه الدالة بفك تشفير نص مشفر باستخدام AES-128
    :param cipher_text: النص المشفر بصيغة Base64
    :param key: مفتاح التشفير (16 حرفًا)
    :return: النص الأصلي بعد فك التشفير
    """

    # تحويل المفتاح من نص إلى Bytes
    key_bytes = key.encode("utf-8")

    # فك ترميز Base64 للحصول على البيانات المشفرة الأصلية (Bytes)
    encrypted_bytes = base64.b64decode(cipher_text)

    # إنشاء كائن AES بنفس المفتاح ونفس نمط التشفير المستخدم
    cipher = AES.new(key_bytes, AES.MODE_ECB)

    # فك التشفير ثم إزالة Padding
    decrypted_bytes = unpad(
        cipher.decrypt(encrypted_bytes),
        AES.block_size
    )

    # تحويل الناتج من Bytes إلى نص عادي
    return decrypted_bytes.decode("utf-8")


# ======================================================
# Route صفحة AES (واجهة المستخدم)
# ======================================================
@aes_bp.route("/", methods=["GET", "POST"])
def aes_page():
    """
    هذه الدالة تتحكم في صفحة AES
    وتنفذ التشفير أو فك التشفير حسب اختيار المستخدم
    """

    # قيم افتراضية لمنع الأخطاء عند أول تحميل للصفحة
    result = ""     # نتيجة التشفير أو فك التشفير
    text = ""       # النص المدخل
    key = ""        # مفتاح التشفير
    mode = "encrypt"  # الوضع الافتراضي (تشفير)

    # تنفيذ العمليات فقط عند إرسال النموذج
    if request.method == "POST":

        # استقبال النص من المستخدم
        text = request.form.get("text")

        # استقبال المفتاح
        key = request.form.get("key")

        # استقبال نوع العملية (encrypt أو decrypt)
        mode = request.form.get("mode")

        # التحقق من طول المفتاح
        # AES-128 يحتاج مفتاحًا بطول 16 بايت
        if len(key) != 16:
            result = "❌ المفتاح يجب أن يكون 16 حرفًا (AES-128)"
        else:
            try:
                # إذا كانت العملية تشفير
                if mode == "encrypt":
                    result = aes_encrypt(text, key)

                # إذا كانت العملية فك تشفير
                elif mode == "decrypt":
                    result = aes_decrypt(text, key)

            # معالجة أي خطأ غير متوقع
            except Exception as e:
                result = f"❌ خطأ: {str(e)}"

    # إرسال البيانات إلى صفحة HTML لعرضها
    return render_template(
        "aes.html",
        result=result,
        text=text,
        key=key,
        mode=mode
    )
