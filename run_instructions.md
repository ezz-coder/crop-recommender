# 📖 تعليمات التشغيل - نظام توصية المحاصيل

## 📁 هيكل المشروع
```
crop-recommender/
├── train_model.py          # سكريبت تدريب الموديل
├── app.py                  # تطبيق Streamlit
├── requirements.txt        # المتطلبات
├── Crop_recommendation.csv # بيانات التدريب
├── crop_model.pkl          # الموديل المدرب (ينشأ بعد التدريب)
├── .gitignore              # ملفات يتم تجاهلها في Git
├── README.md               # توثيق المشروع بالإنجليزية
└── run_instructions.md     # هذا الملف
```

---

## 🔧 المتطلبات المسبقة

1. **Python 3.8 أو أحدث**
2. **Git** (لرفع المشروع على GitHub)
3. **حساب على GitHub** و **Streamlit Cloud** (للنشر)

---

## ▶️ الخطوة 1: تشغيل `train_model.py` (تدريب الموديل)

### أ) تأكد من وجود ملف البيانات
ضع ملف `Crop_recommendation.csv` في نفس مجلد المشروع.

### ب) ثبت المتطلبات
```bash
# فتح التيرمينال في مجلد المشروع
cd C:\crop-recommender

# إنشاء بيئة افتراضية (اختياري لكن مُوصى به)
python -m venv venv
venv\Scripts\activate  # على Windows
# source venv/bin/activate  # على Linux/Mac

# تثبيت المكتبات
pip install -r requirements.txt
```

### ج) تشغيل التدريب
```bash
python train_model.py
```

### د) ما سيحدث:
- ✅ قراءة البيانات (2200+ صف، 22 محصول)
- ✅ تقسيم البيانات 80% تدريب / 20% اختبار
- ✅ تدريب RandomForestClassifier (200 شجرة)
- ✅ عرض الدقة وتقرير التصنيف
- ✅ حفظ الموديل في `crop_model.pkl`

### هـ) الناتج المتوقع:
```
📂 جاري قراءة البيانات...
✅ تم قراءة 2200 صف
📊 عدد المحاصيل المختلفة: 22
✂️ تقسيم البيانات (80% تدريب / 20% اختبار)...
📚 بيانات التدريب: 1760 صف
🧪 بيانات الاختبار: 440 صف
🤖 جاري تدريب RandomForestClassifier...
✅ انتهى التدريب
📈 دقة الموديل: 99.32%
💾 جاري حفظ الموديل في crop_model.pkl...
✅ تم حفظ الموديل بنجاح!
```

---

## 🌐 الخطوة 2: تشغيل `app.py` (تطبيق Streamlit)

### أ) تأكد من وجود `crop_model.pkl`
يجب أن يكون ملف الموديل موجوداً (ينشأ بعد تشغيل train_model.py).

### ب) تشغيل التطبيق
```bash
# في نفس التيرمينال (مع تفعيل venv)
streamlit run app.py
```

### ج) ما سيحدث:
- يفتح المتصفح تلقائياً على `http://localhost:8501`
- واجهة عربية بسيطة وجميلة
- 7 حقول إدخال للبيانات
- زر "احسب أنسب محصول"
- عرض النتيجة + أفضل 3 ترشيحات + رسم بياني

### د) واجهة التطبيق:
```
🌾 نظام توصية المحاصيل
أدخل بيانات تربتك واحصل على أنسب محصول للزراعة

🧪 العناصر الغذائية          🌤️ الظروف البيئية
├─ النيتروجين (N): 90       ├─ درجة الحرارة: 25°C
├─ الفوسفور (P): 42        ├─ الرطوبة: 80%
├─ البوتاسيوم (K): 43      ├─ الحموضة (pH): 6.5
                            └─ الأمطار: 200 مم

[ 🔍 احسب أنسب محصول ]

✅ أنسب محصول: rice
🏆 أفضل 3 ترشيحات:
  1. rice: 95.2%
  2. maize: 3.1%
  3. chickpea: 1.2%
📊 رسم بياني تفاعلي للاحتمالات
```

---

## ☁️ الخطوة 3: رفع المشروع على GitHub

### أ) إنشاء مستودع جديد على GitHub
1. ادخل على [github.com](https://github.com)
2. اضغط **New repository**
3. الاسم: `crop-recommender`
4. اجعله **Public** (مطلوب لـ Streamlit Cloud المجاني)
5. لا تضيف README أو .gitignore أو license (لدينا بالفعل)
6. اضغط **Create repository**

### ب) ربط المجلد المحلي بـ GitHub
```bash
# في مجلد المشروع
cd C:\crop-recommender

# تهيئة Git
git init

# إضافة جميع الملفات (ما عدا المذكورة في .gitignore)
git add .

# أول commit
git commit -m "🌾 Initial commit: Crop Recommendation System"

# ربط بالريموت (استبدل YOUR_USERNAME باسم مستخدمك)
git remote add origin https://github.com/YOUR_USERNAME/crop-recommender.git

# رفع الكود
git branch -M main
git push -u origin main
```

### ج) التحقق
- ادخل على `https://github.com/YOUR_USERNAME/crop-recommender`
- تأكد من ظهور جميع الملفات ما عدا `crop_model.pkl` و `venv/` و `__pycache__/`

---

## 🚀 الخطوة 4: النشر على Streamlit Cloud

### أ) الدخول لـ Streamlit Cloud
1. اذهب إلى [share.streamlit.io](https://share.streamlit.io)
2. سجل دخول بـ **GitHub** (Authorize access)

### ب) إنشاء تطبيق جديد
1. اضغط **New app**
2. **Repository**: اختر `YOUR_USERNAME/crop-recommender`
3. **Branch**: `main`
4. **Main file path**: `app.py`
5. اضغط **Deploy!**

### ج) انتظار البناء
- سيظهر شاشة "Building..." ثم "Deploying..."
- يستغرق 2-5 دقائق لأول مرة
- سيثبت المتطلبات من `requirements.txt` تلقائياً

### د) الحصول على الرابط
- بعد النجاح، ستحصل على رابط مثل:
  `https://crop-recommender-xyz.streamlit.app`
- شارك الرابط مع أي شخص!

### ه) تحديث التطبيق لاحقاً
أي تعديل ترفعه على GitHub (`git push`) سيعيد النشر تلقائياً.

---

## 🔧 استكشاف الأخطاء الشائعة

| المشكلة | الحل |
|-----------|-------|
| `ModuleNotFoundError` | تأكد من تشغيل `pip install -r requirements.txt` |
| `FileNotFoundError: crop_model.pkl` | شغّل `python train_model.py` أولاً |
| `Port already in use` | استخدم `streamlit run app.py --server.port 8502` |
| خطأ في النشر على Streamlit Cloud | تأكد أن المستودع **Public** وأن `app.py` في الجذر |
| الموديل لا يتنبأ بشكل صحيح | تأكد من أن بيانات الإدخال في النطاقات الصحيحة |

---

## 📝 نصائح إضافية

### لتحسين الموديل:
- جرب خوارزميات أخرى (XGBoost, LightGBM)
- أضف Feature Engineering
- استخدم Cross-Validation

### لتخصيص الواجهة:
- غير الألوان في CSS داخل `app.py`
- أضف حقول إدخال إضافية
- أضف دعم لغات أخرى

### للأمان:
- لا ترفع ملفات `.env` أو أسرار
- استخدم `st.secrets` للمفاتيح الحساسة على Streamlit Cloud

---

## 📞 الدعم

إذا واجهت أي مشكلة:
1. راجع رسائل الخطأ في التيرمينال
2. تحقق من [Streamlit Docs](https://docs.streamlit.io)
3. راجع [Scikit-learn Docs](https://scikit-learn.org)

---

**🎉 مبروك! نظامك جاهز للاستخدام والنشر!**