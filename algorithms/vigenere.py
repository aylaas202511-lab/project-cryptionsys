# # =========================
# # استيراد مكتبات Flask
# # =========================
# # Blueprint: لتنظيم التطبيق وتقسيم المسارات
# # render_template: لعرض صفحات HTML
# # request: لاستقبال البيانات من المستخدم
# from flask import Blueprint, render_template, request

# # =========================
# # إنشاء Blueprint
# # =========================
# # "vigenere" اسم الـ Blueprint
# # __name__ لتحديد مكان الملف
# # url_prefix="/vigenere" يعني أن الرابط سيكون /vigenere
# vigenere_bp = Blueprint(
#     "vigenere",
#     __name__,
#     url_prefix="/vigenere"
# )

# # =========================
# # تعريف الأبجدية المستخدمة
# # =========================
# # الأبجدية الإنجليزية فقط (A إلى Z)
# # تستخدم لربط كل حرف بقيمته الرقمية
# ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# # ======================================================
# # دالة تشفير Vigenère
# # ======================================================
# def vigenere_encrypt(plaintext, key):
#     """
#     تقوم هذه الدالة بتشفير النص باستخدام خوارزمية Vigenère Cipher

#     :param plaintext: النص الأصلي
#     :param key: مفتاح التشفير (يمكن أن يكون أقصر من النص وسيكرر تلقائيًا)
#     :return: النص المشفر
#     """

#     # تحويل النص والمفتاح إلى حروف كبيرة
#     # وإزالة المسافات من النص
#     plaintext = plaintext.upper().replace(" ", "")
#     key = key.upper()

#     # متغير لتجميع النص المشفر
#     ciphertext = ""

#     # المرور على كل حرف في النص الأصلي
#     for i in range(len(plaintext)):

#         # القيمة الرقمية للحرف الأصلي
#         p_val = ALPHABET.index(plaintext[i])

#         # القيمة الرقمية لحرف المفتاح المقابل
#         # i % len(key) لتكرار المفتاح إذا كان أقصر من النص
#         k_val = ALPHABET.index(key[i % len(key)])

#         # معادلة التشفير (جمع modulo 26)
#         c_val = (p_val + k_val) % 26

#         # تحويل القيمة إلى حرف وإضافتها للنص المشفر
#         ciphertext += ALPHABET[c_val]

#     # إرجاع النص المشفر
#     return ciphertext

# # ======================================================
# # دالة فك تشفير Vigenère
# # ======================================================
# def vigenere_decrypt(ciphertext, key):
#     """
#     تقوم هذه الدالة بفك تشفير نص مشفر باستخدام Vigenère Cipher

#     :param ciphertext: النص المشفر
#     :param key: مفتاح التشفير
#     :return: النص الأصلي بعد فك التشفير
#     """

#     # تحويل النص المشفر والمفتاح إلى حروف كبيرة
#     # وإزالة المسافات من النص
#     ciphertext = ciphertext.upper().replace(" ", "")
#     key = key.upper()

#     # متغير لتجميع النص الأصلي
#     plaintext = ""

#     # المرور على كل حرف مشفر
#     for i in range(len(ciphertext)):

#         # القيمة الرقمية للحرف المشفر
#         c_val = ALPHABET.index(ciphertext[i])

#         # القيمة الرقمية لحرف المفتاح المقابل
#         k_val = ALPHABET.index(key[i % len(key)])

#         # معادلة فك التشفير (طرح modulo 26)
#         p_val = (c_val - k_val) % 26

#         # تحويل القيمة إلى حرف وإضافته للنص الأصلي
#         plaintext += ALPHABET[p_val]

#     # إرجاع النص الأصلي
#     return plaintext

# # =========================
# # Route صفحة Vigenère
# # =========================
# @vigenere_bp.route("/", methods=["GET", "POST"])
# def vigenere_page():
#     """
#     هذه الدالة تتحكم في صفحة Vigenère Cipher
#     وتنفذ التشفير أو فك التشفير حسب اختيار المستخدم
#     """

#     # قيم افتراضية عند تحميل الصفحة
#     text = ""        # النص
#     key = ""         # المفتاح
#     result = ""      # النتيجة (مشفر أو مفكوك)
#     mode = "encrypt" # الوضع الافتراضي

#     # تنفيذ العملية فقط عند إرسال الفورم
#     if request.method == "POST":

#         # استقبال النص من المستخدم
#         text = request.form.get("text", "")

#         # استقبال المفتاح
#         key = request.form.get("key", "")
       

#         # استقبال نوع العملية (encrypt أو decrypt)
#         mode = request.form.get("mode")

#         # التأكد من وجود مفتاح قبل تنفيذ العملية
#         if key:
#             if mode == "encrypt":
#                 result = vigenere_encrypt(text, key)  # تنفيذ التشفير
#             else:
#                 result = vigenere_decrypt(text, key)  # تنفيذ فك التشفير

#     # إرسال البيانات إلى صفحة HTML لعرضها للمستخدم
#     return render_template(
#         "vigenere.html",
#         text=text,
#         key=key,
#         mode=mode,
#         result=result
#     )
# =========================
# استيراد مكتبات Flask
# =========================
from flask import Blueprint, render_template, request

# =========================
# إنشاء Blueprint
# =========================
vigenere_bp = Blueprint(
    "vigenere",
    __name__,
    url_prefix="/vigenere"
)

# =========================
# تعريف الأبجدية
# =========================
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ======================================================
# التحقق من أن المفتاح حروف فقط (ليس أرقام)
# ======================================================
def is_valid_vigenere_key(key: str) -> bool:
    """
    المفتاح يجب أن يحتوي على حروف إنجليزية فقط
    ويرفض الأرقام أو الرموز
    """
    return key.isalpha()


# ======================================================
# دالة تشفير Vigenère
# ======================================================
def vigenere_encrypt(text: str, key: str) -> str:

    text = text.upper()
    key = key.upper()

    result = ""
    key_index = 0

    for char in text:
        if char.isalpha():
            p_val = ALPHABET.index(char)
            k_val = ALPHABET.index(key[key_index % len(key)])
            c_val = (p_val + k_val) % 26
            result += ALPHABET[c_val]
            key_index += 1
        else:
            result += char

    return result


# ======================================================
# دالة فك تشفير Vigenère
# ======================================================
def vigenere_decrypt(text: str, key: str) -> str:

    text = text.upper()
    key = key.upper()

    result = ""
    key_index = 0

    for char in text:
        if char.isalpha():
            c_val = ALPHABET.index(char)
            k_val = ALPHABET.index(key[key_index % len(key)])
            p_val = (c_val - k_val) % 26
            result += ALPHABET[p_val]
            key_index += 1
        else:
            result += char

    return result


# =========================
# Route صفحة فيجنر
# =========================
@vigenere_bp.route("/", methods=["GET", "POST"])
def vigenere_page():

    text = ""
    key = ""
    result = ""
    mode = "encrypt"

    if request.method == "POST":

        text = request.form.get("text", "")
        key = request.form.get("key", "")
        mode = request.form.get("mode", "encrypt")

        # ❌ رفض المفتاح إذا كان أرقام
        if not key:
            result = "❌ يجب إدخال مفتاح"
        elif not is_valid_vigenere_key(key):
            result = "❌ مفتاح فيجنر يجب أن يكون حروفًا فقط وليس أرقامًا"
        else:
            if mode == "encrypt":
                result = vigenere_encrypt(text, key)
            else:
                result = vigenere_decrypt(text, key)

    return render_template(
        "vigenere.html",
        text=text,
        key=key,
        mode=mode,
        result=result
    )

