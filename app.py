import streamlit as st
import google.generativeai as genai

# 1. إعداد النموذج (استخدم مفتاحك هنا)
genai.configure(api_key="AQ.Ab8RN6K5LyG7r2gY33TJd4FOnPjzzbwR_idQXbc7BBAdQIGQOw")
model = genai.GenerativeModel('gemini-3.5-flash')

st.title("⚽ محلل كأس العالم 2026 الذكي")

# 2. القائمة المنسدلة للتحكم
option = st.selectbox(
    'اختر المصدر الذي تريد تحليله:',
    ('كأس العالم 2026 - الرسمي', 'إحصائيات FBref', 'تقييمات WhoScored'))

# قاموس الروابط
urls = {
    'كأس العالم 2026 - الرسمي': "https://www.fifa.com/fifaplus/en/tournaments/mens/worldcup/2026",
    'إحصائيات FBref': "https://fbref.com/en/comps/1/World-Cup-Stats",
    'تقييمات WhoScored': "https://www.whoscored.com/"
}

# 3. زر التنفيذ
if st.button("تحليل البيانات"):
    selected_url = urls[option]
    st.write(f"جاري سحب وتحليل البيانات من: {option}...")
    
    with st.spinner('يرجى الانتظار، الذكاء الاصطناعي يقوم بالتحليل...'):
        prompt = f"قم بزيارة الرابط التالي: {selected_url}. استخرج أهم البيانات والإحصائيات الحالية لهذه البطولة، قدمها في جدول، ثم اكتب تحليلاً فنياً للأداء العام."
        response = model.generate_content(prompt)
        
        st.write("### نتيجة التحليل:")
        st.write(response.text)

# 4. زر صناعة المحتوى
if st.button("إنشاء منشور إنستغرام"):
    selected_url = urls[option]
    st.write("جاري صياغة المحتوى...")
    
    ig_prompt = f"بناءً على محتوى الرابط: {selected_url}، اكتب لي منشور إنستغرام احترافي ومثير يتضمن عنواناً، ملخصاً تحليلياً، و 5 هاشتاقات قوية."
    ig_response = model.generate_content(ig_prompt)
    
    st.text_area("انسخ محتوى الإنستغرام:", ig_response.text, height=200)

# تعليمات للمستخدم
st.sidebar.info("ملاحظة: تأكد من وضع مفتاح API صحيح في الكود للعمل.")
