import streamlit as st
from utils import validate_urls
from crawler import crawl_site
from llm_processor import extract_modules

st.set_page_config(page_title="Doc Module Extractor")

st.title("📄 Documentation Module Extractor")

urls_input = st.text_area(
    "Enter help documentation URLs (one per line)"
)

if st.button("Extract Modules"):
    urls = [u.strip() for u in urls_input.split("\n") if u.strip()]

    valid_urls = validate_urls(urls)
    if not valid_urls:
        st.error("No valid URLs provided")
    else:
        with st.spinner("Crawling documentation..."):
            pages = crawl_site(valid_urls)

        with st.spinner("Analyzing content with AI..."):
            result = extract_modules(pages)

        st.json(result)
