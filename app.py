import streamlit as st
import google.generativeai as genai

# إعداد مفتاح الـ API
genai.configure(api_key="AIzaSyBi8eGqHpLx3a5sNBWXxXCxuJEeWLeATRs")

# إعداد النموذج مع تفعيل ميزة البحث (Grounding)
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("⚽ محلل كأس العالم الذكي (سحب مباشر)")

# إدخال رابط أو اسم البطولة
url = st.text_input("ضع رابط الصفحة أو اسم البطولة:", "https://fbref.com/en/comps/1/World-Cup-Stats")

if st.button("اسحب وحلل البيانات"):
    with st.spinner('جاري الاتصال بالموقع وتحليل البيانات...'):
        # الطلب الذي يوجه النموذج للبحث في الرابط وتحليل البيانات
        prompt = f"قم بزيارة الرابط التالي: {url}. استخرج الجداول الإحصائية المتاحة، قم بتحليلها، وقدم لي جدولاً بالنتائج، ثم قدم رؤية تحليلية للأداء."
        
        response = model.generate_content(prompt)
        
        st.write("### نتيجة التحليل والبيانات:")
        st.write(response.text)

# زر صناعة المحتوى
if st.button("اصنع محتوى إنستغرام بناءً على التحليل"):
    ig_prompt = "بناءً على التحليل السابق، اصنع منشور إنستغرام جذاب."
    ig_response = model.generate_content(ig_prompt)
    st.text_area("منشور الإنستغرام:", ig_response.text)