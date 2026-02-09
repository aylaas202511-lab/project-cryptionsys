from flask import Flask, send_from_directory

# ===== استيراد الخوارزميات =====
from algorithms.addition import addition_bp
from algorithms.des import des_bp
from algorithms.aes import aes_bp
from algorithms.transposition import transposition_bp
from algorithms.multiplication import multiplication_bp
from algorithms.general_monoalphabetic import general_mono_bp
from algorithms.autokey import autokey_bp
from algorithms.vigenere import vigenere_bp
from algorithms.otp import otp_bp
from algorithms.keyed_transposition import keyed_transposition_bp
from algorithms.combined_transposition import combined_transposition_bp


# ===== إنشاء التطبيق =====
app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# ===== تسجيل Blueprints =====
app.register_blueprint(addition_bp)
app.register_blueprint(des_bp)
app.register_blueprint(aes_bp)
app.register_blueprint(transposition_bp)
app.register_blueprint(multiplication_bp)
app.register_blueprint(general_mono_bp)
app.register_blueprint(autokey_bp)
app.register_blueprint(vigenere_bp)
app.register_blueprint(otp_bp)
app.register_blueprint(keyed_transposition_bp)
app.register_blueprint(combined_transposition_bp)


# ===== الصفحات العامة (Static) =====
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/article")
def article():
    return send_from_directory(".", "article.html")


# ===== تشغيل السيرفر =====
if __name__ == "__main__":
    app.run()
