import streamlit as st
from ocr import extract_text
from rules import validate
from db import init_db, save_product, fetch_all

init_db()

st.title("📦 PackAlyzer Phase 2 Prototype")

# Upload flow
uploaded = st.file_uploader("Upload a product image", type=["jpg", "png"])
if uploaded:
    with open("temp.jpg", "wb") as f:
        f.write(uploaded.read())

    text = extract_text("temp.jpg")
    score, missing = validate(text)
    save_product("Uploaded Product", "temp.jpg", score, missing)

    st.subheader("Extracted Text")
    st.write(text)

    st.subheader("Compliance Score")
    st.progress(score / 100)
    st.write(f"{score:.1f}%")

    if missing:
        st.error(f"Missing fields: {', '.join(missing)}")
    else:
        st.success("All fields present ✅")

# Display stored products
st.subheader("📊 Stored Products Compliance Report")
rows = fetch_all()
for row in rows:
    st.write(f"Product: {row[1]}")
    st.write(f"Score: {row[3]}% | Missing: {row[4]}")
    st.markdown("---")
