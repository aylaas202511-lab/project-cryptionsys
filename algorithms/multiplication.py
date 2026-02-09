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

# "multiplication" اسم الـ Blueprint
# __name__ لتحديد مكان الملف
# url_prefix="/multiplication" يعني أن الرابط سيكون /multiplication
multiplication_bp = Blueprint(
    "multiplication",
    __name__,
    url_prefix="/multiplication"
)


# =========================
# دوال رياضية مساعدة
# =========================

def gcd(a, b):
    """
    إيجاد القاسم المشترك الأكبر (GCD)
    يستخدم للتحقق من صلاحية مفتاح التشفير
    """
    while b != 0:
        a, b = b, a % b
    return a


def mod_inverse(k, m=26):
    """
    إيجاد المعكوس الضربي للمفتاح modulo 26

    أي عدد i يحقق:
    (k * i) % 26 = 1
    """
    for i in range(1, m):
        if (k * i) % m == 1:
            return i
    return None


# =========================
# خوارزمية التشفير بالضرب
# =========================
def multiplicative_cipher(text: str, key: int, encrypt: bool = True) -> str:
    """
    تقوم هذه الدالة بتشفير أو فك تشفير نص باستخدام
    Multiplicative Cipher

    :param text: النص المراد تشفيره أو فك تشفيره
    :param key: مفتاح التشفير (عدد صحيح)
    :param encrypt:
        - True  → تشفير
        - False → فك تشفير
    :return: النص الناتج بعد العملية
    """

    # التحقق من أن المفتاح صالح
    # يجب أن يكون المفتاح أوليًا مع 26
    if gcd(key, 26) != 1:
        raise ValueError("المفتاح غير صالح (يجب أن يكون أوليًا مع 26)")

    # متغير لتجميع النتيجة النهائية
    result = ""

    # حساب المعكوس الضربي للمفتاح في حالة فك التشفير
    inverse_key = mod_inverse(key) if not encrypt else None

    # المرور على كل حرف في النص
    for char in text:

        # التحقق هل الحرف أبجدي
        if char.isalpha():

            # تحديد الأساس حسب حالة الحرف
            base = ord('A') if char.isupper() else ord('a')

            # إيجاد الموضع العددي للحرف (0–25)
            position = ord(char) - base

            # في حالة التشفير
            if encrypt:
                # تطبيق معادلة التشفير بالضرب
                new_position = (position * key) % 26

            # في حالة فك التشفير
            else:
                # استخدام المعكوس الضربي
                new_position = (position * inverse_key) % 26

            # تحويل الموضع الجديد إلى حرف
            result += chr(base + new_position)

        else:
            # ترك الأرقام والرموز والمسافات بدون تغيير
            result += char

    # إرجاع النص النهائي
    return result


# =========================
# Route صفحة Multiplicative Cipher
# =========================
@multiplication_bp.route("/", methods=["GET", "POST"])
def multiplication_page():
    """
    هذه الدالة تتحكم في صفحة خوارزمية الضرب
    وتنفذ التشفير أو فك التشفير حسب اختيار المستخدم
    """

    # قيم افتراضية عند تحميل الصفحة
    result = ""    # النتيجة
    text = ""      # النص المدخل
    key = 1        # مفتاح التشفير
    mode = "encrypt"  # الوضع الافتراضي
    error = ""     # رسالة الخطأ إن وجدت

    # تنفيذ العملية فقط عند إرسال الفورم
    if request.method == "POST":

        # استقبال النص من المستخدم
        text = request.form.get("text", "")

        # استقبال المفتاح وتحويله إلى عدد صحيح
        key = int(request.form.get("key", 1))

        # استقبال نوع العملية (encrypt أو decrypt)
        mode = request.form.get("mode")

        try:
            # تنفيذ التشفير أو فك التشفير
            if mode == "encrypt":
                result = multiplicative_cipher(text, key, encrypt=True)
            else:
                result = multiplicative_cipher(text, key, encrypt=False)

        # في حالة إدخال مفتاح غير صالح
        except ValueError as e:
            error = str(e)

    # إرسال البيانات إلى صفحة HTML
    return render_template(
        "multiplication.html",
        text=text,
        key=key,
        mode=mode,
        result=result,
        error=error
    )
