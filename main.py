import pandas as pd
import streamlit as st

# Ma'lumotlar
data = {
    "Ismlar": ["Ali", "Vali", "Hasan", "Husan", "Rustam"],
    "Yoshlar": [20, 25, 30, 35, 40],
    "Shaharlar": ["Toshkent", "Samarqand", "Buxoro", "Qarshi", "Andijon"]
}

# Dataframe yaratish
df = pd.DataFrame(data)

# Streamlit foydalanuvchi interfeysi yaratish
st.title("Ma'lumotlar Jadvalli")
st.write("Jadvallga qidirish va tartiblash imkoniyatiga ega")

# Qidirish qismi
search_input = st.text_input("Qidirish")

# Tartiblash qismi
sort_by = st.selectbox("Tartiblash", ["Ismlar", "Yoshlar", "Shaharlar"])

# Jadvallni chiqarish
if search_input:
    df_filtered = df[df["Ismlar"].str.contains(search_input, case=False)]
    st.write(df_filtered)
elif sort_by:
    df_sorted = df.sort_values(by=sort_by)
    st.write(df_sorted)
else:
    st.write(df)
```

Bu kodda, Streamlit kutubxonasidan foydalanib, ma'lumotlar jadvallini yaratib, qidirish va tartiblash imkoniyatiga ega qiladigan foydalanuvchi interfeysi yaratiladi. Foydalanuvchi interfeysida qidirish qismi, tartiblash qismi va jadvallni chiqarish qismi mavjud.
