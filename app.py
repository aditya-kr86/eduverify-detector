import streamlit as st
from src.gemini_engine import GeminiEngine
from src.scraper import WebScraper
from src.ocr_processor import ImageProcessor

st.set_page_config(
    page_title="EduVerify Advanced Framework",
    page_icon="🛡️",
    layout="wide"
)

# Instantiate engine caches to save initialization overhead
@st.cache_resource
def init_engine():
    return GeminiEngine()

try:
    engine = init_engine()
except Exception as e:
    st.error("⚠️ SDK Configuration Missing. Make sure the GEMINI_API_KEY environment variable is exported correctly.")
    st.stop()

st.title("🛡️ EduVerify Pro: Advanced Misinformation Analysis Engine")
st.caption("Advanced data engine using structural JSON validations to assess media credibility for digital students.")

# Dynamic routing using clean UI tabs
tab1, tab2, tab3 = st.tabs(["🔗 Scan URL", "📝 Paste Raw Text", "📸 Upload Verification Screenshot"])
content_payload = None

with tab1:
    url_input = st.text_input("Analyze Article Link:", placeholder="https://example-news-site.com/article-path")
    if url_input:
        with st.spinner("Scraping clean article body..."):
            try:
                content_payload = WebScraper.extract_article_text(url_input)
                st.success("Successfully scraped core content blocks!")
            except Exception as e:
                st.error(str(e))

with tab2:
    text_input = st.text_area("Paste Article Paragraphs:", height=200, placeholder="Paste suspect social copy or article chunks...")
    if text_input:
        content_payload = text_input

with tab3:
    uploaded_image = st.file_uploader("Upload Verification Screenshot", type=["png", "jpg", "jpeg"])
    if uploaded_image:
        try:
            content_payload = ImageProcessor.process_image_bytes(uploaded_image)
            st.image(content_payload, caption="Uploaded Ingestion Payload", width=400)
        except Exception as e:
            st.error(str(e))

# Primary Processing Layer Trigger
if content_payload:
    if st.button("Execute Verification Framework Run", type="primary"):
        with st.spinner("Executing Deep Structural Analysis via Gemini..."):
            try:
                # Calls the engine returning a reliable native Python object based on Pydantic configuration
                report = engine.analyze_content(content_payload)
                
                st.markdown("---")
                st.subheader("📊 Engine Execution Evaluation Matrix")
                
                # Visual Metric Dashboard Layer Layout
                m1, m2, m3 = st.columns(3)
                with m1:
                    # Dynamically coloring value based on danger levels
                    score_color = "🟢" if report.credibility_score > 70 else "🟡" if report.credibility_score > 40 else "🔴"
                    st.metric("Credibility Score Index", f"{report.credibility_score} / 100", help="100 implies verified objective truth.")
                with m2:
                    st.metric("Engine Final Verdict", report.verdict)
                with m3:
                    st.metric("Systemic Bias Classification", report.bias.bias_rating)
                
                # Splitting detailed components into column segments
                col_left, col_right = st.columns(2)
                
                with col_left:
                    st.info(f"💡 **Student Media Literacy Takeaway:**\n\n{report.educational_takeaway}")
                    st.subheader("📝 Trustworthy Summary (Core Objective Facts)")
                    for point in report.trustworthy_summary:
                        st.markdown(f"- {point}")
                
                with col_right:
                    st.subheader("🚩 Detected Red Flags & Fallacies")
                    if not report.flags:
                        st.success("No distinct manipulation tactics or logical fallacies identified.")
                    else:
                        for flag in report.flags:
                            with st.expander(f"⚠️ {flag.flag_type}: '{flag.target_text[:40]}...'"):
                                st.markdown(f"**Exact Phrase:** *\"{flag.target_text}\"*")
                                st.markdown(f"**Why it's flagged:** {flag.explanation}")
                                
            except Exception as e:
                st.error(f"Execution Error occurred: {str(e)}")