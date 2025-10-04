import streamlit as st
from extract import extract_text
from classify import classify
from routing import route_document
from save import save_to_folder

st.title("📄 Document Classification & Routing Agent")

uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    text = extract_text("temp.pdf")

    st.subheader("Extracted Text Preview")
    st.text(text[:500] + "..." if len(text) > 500 else text)

    label, score = classify(text)
    st.subheader("Classification Result")
    st.write(f"**Type:** {label}")
    st.write(f"**Confidence:** {score:.2f}")

    dept = route_document(label)
    st.subheader("Suggested Routing")
    st.success(f"Send to → {dept}")

    # Save file into respective folder
    saved_path = save_to_folder("temp.pdf", label)

    st.subheader("File Saved To:")
    st.write(saved_path)
