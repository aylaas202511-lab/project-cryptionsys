# =========================
# استيراد مكتبات Flask
# =========================
from flask import Blueprint, render_template, request

# =========================
# إنشاء Blueprint
# =========================
addition_bp = Blueprint(
    "addition",
    __name__,
    url_prefix="/addition"
)

# =========================
# خوارزمية قيصر
# =========================
def additive_cipher(text: str, key: int, encrypt: bool = True) -> str:

    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            if encrypt:
                shifted = (ord(char) - base + key) % 26
            else:
                shifted = (ord(char) - base - key) % 26

            result += chr(base + shifted)
        else:
            result += char

    return result


# =========================
# Route صفحة مشفر الجمع
# =========================
@addition_bp.route("/", methods=["GET", "POST"])
def addition_page():

    text = ""
    key = 0
    result = ""
    mode = "encrypt"

    if request.method == "POST":

        text = request.form.get("text", "")
        mode = request.form.get("mode", "encrypt")

        # قراءة المفتاح بأمان
        try:
            key = int(request.form.get("key", 0))
        except ValueError:
            result = "❌ المفتاح يجب أن يكون رقمًا صحيحًا"
            return render_template(
                "addition.html",
                text=text,
                key=key,
                mode=mode,
                result=result
            )

        # ✅ التحقق من المجال
        if key < 0 or key > 25:
            result = "❌ قيمة المفتاح يجب أن تكون بين 0 و 25 فقط"
        else:
            if mode == "encrypt":
                result = additive_cipher(text, key, encrypt=True)
            else:
                result = additive_cipher(text, key, encrypt=False)

    return render_template(
        "addition.html",
        text=text,
        key=key,
        mode=mode,
        result=result
    )
