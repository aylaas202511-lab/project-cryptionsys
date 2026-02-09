import math

def encrypt_transposition(plaintext, num_cols):
    # إزالة المسافات لتبسيط العملية كما في الأنظمة الكلاسيكية (اختياري)
    plaintext = plaintext.replace(" ", "")
    
    # حساب عدد الصفوف المطلوبة
    num_rows = math.ceil(len(plaintext) / num_cols)
    
    # ملء النص في مصفوفة (جدول) - سطر بسطر
    grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
    
    for i, char in enumerate(plaintext):
        row = i // num_cols
        col = i % num_cols
        grid[row][col] = char
    
    # استخراج النص المشفر - عمود بعمود
    ciphertext = ""
    for col in range(num_cols):
        for row in range(num_rows):
            if grid[row][col] != '':
                ciphertext += grid[row][col]
                
    return ciphertext

def decrypt_transposition(ciphertext, num_cols):
    num_rows = math.ceil(len(ciphertext) / num_cols)
    # عدد الخلايا الفارغة في آخر صف (إن وجدت)
    num_shards = (num_rows * num_cols) - len(ciphertext)
    
    # إنشاء جدول فارغ
    grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
    
    # ملء الجدول بالخلف (عمود بعمود)
    idx = 0
    for col in range(num_cols):
        for row in range(num_rows):
            # التأكد من عدم ملء الخلايا التي يجب أن تظل فارغة في النهاية
            if row == num_rows - 1 and col >= num_cols - num_shards:
                continue
            
            if idx < len(ciphertext):
                grid[row][col] = ciphertext[idx]
                idx += 1
                
    # قراءة النص الأصلي - سطر بسطر
    plaintext = ""
    for row in range(num_rows):
        for col in range(num_cols):
            plaintext += grid[row][col]
            
    return plaintext

# --- تجربة الكود بناءً على المثال في الصورة ---
# النص الافتراضي للمثال (بناءً على الحروف في الجدول)
message = "meetmeatherektp" 
columns = 4

encrypted = encrypt_transposition(message, columns)
decrypted = decrypt_transposition(encrypted, columns)

print(f"النص الأصلي: {message}")
print(f"النص المشفر: {encrypted}")
print(f"فك التشفير:  {decrypted}")