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

# "general_mono" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/general-mono" يعني أن الرابط سيكون /general-mono
general_mono_bp = Blueprint(
    "general_mono",
    __name__,
    url_prefix="/general-mono"
)


# =========================
# تعريف أبجديات التشفير
# =========================

# الأبجدية الأصلية (Plaintext Alphabet)
PLAINTEXT = "abcdefghijklmnopqrstuvwxyz"

# الأبجدية المشفرة (Ciphertext Alphabet)
# كل حرف في PLAINTEXT يقابله حرف في نفس الموضع هنا
CIPHERTEXT = "noatrbecfuxdqgylkhvijmpzsw"


# ======================================================
# دالة التشفير وفك التشفير أحادي الاستبدال
# ======================================================
def monoalphabetic_cipher(text, encrypt=True):
    """
    تقوم هذه الدالة بتشفير أو فك تشفير نص باستخدام
    Monoalphabetic Substitution Cipher

    :param text: النص المراد معالجته
    :param encrypt:
        - True  → تشفير
        - False → فك تشفير
    :return: النص الناتج بعد العملية
    """

    # متغير لتجميع النتيجة النهائية
    result = ""

    # المرور على كل حرف في النص
    for char in text:

        # التحقق هل الحرف أبجدي
        if char.isalpha():

            # حفظ حالة الحرف (كبير أو صغير)
            is_upper = char.isupper()

            # تحويل الحرف إلى صغير لتسهيل المعالجة
            char = char.lower()

            # في حالة التشفير
            if encrypt:
                # إيجاد موقع الحرف في الأبجدية الأصلية
                index = PLAINTEXT.index(char)

                # استبدال الحرف بالحرف المقابل في الأبجدية المشفرة
                new_char = CIPHERTEXT[index]

            # في حالة فك التشفير
            else:
                # إيجاد موقع الحرف في الأبجدية المشفرة
                index = CIPHERTEXT.index(char)

                # استرجاع الحرف الأصلي من الأبجدية الأصلية
                new_char = PLAINTEXT[index]

            # إعادة الحرف إلى حالته الأصلية (كبير أو صغير)
            result += new_char.upper() if is_upper else new_char

        else:
            # إذا كان الحرف غير أبجدي (مسافة، رقم، رمز)
            # يتم إضافته كما هو بدون تغيير
            result += char

    # إرجاع النص النهائي
    return result


# =========================
# Route صفحة Monoalphabetic Cipher
# =========================
@general_mono_bp.route("/", methods=["GET", "POST"])
def general_mono_page():
    """
    هذه الدالة تتحكم في صفحة التشفير أحادي الاستبدال
    وتنفذ التشفير أو فك التشفير حسب اختيار المستخدم
    """

    # قيم افتراضية عند تحميل الصفحة
    text = ""      # النص المدخل
    result = ""    # النتيجة
    mode = "encrypt"  # الوضع الافتراضي (تشفير)

    # تنفيذ العملية فقط عند إرسال الفورم
    if request.method == "POST":

        # استقبال النص من المستخدم
        text = request.form.get("text", "")

        # استقبال نوع العملية (encrypt أو decrypt)
        mode = request.form.get("mode")

        # تنفيذ التشفير أو فك التشفير
        if mode == "encrypt":
            result = monoalphabetic_cipher(text, True)
        else:
            result = monoalphabetic_cipher(text, False)

    # إرسال البيانات إلى صفحة HTML لعرضها
    return render_template(
        "general_mono.html",
        text=text,
        result=result,
        mode=mode
    )
