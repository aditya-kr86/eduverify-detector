import streamlit as st
from src.ai_engine import AiEngine
from src.scraper import WebScraper
from src.ocr_processor import ImageProcessor

st.set_page_config(
    page_title="EduVerify : Fake News Detection Engine",
    page_icon="🛡️",
    layout="wide"
)

# Instantiate engine caches to save initialization overhead
@st.cache_resource
def init_engine():
    return AiEngine()

try:
    engine = init_engine()
except Exception as e:
    st.error(f"⚠️ SDK configuration failed: {e}")
    st.stop()

st.title("🛡️ EduVerify : Fake News Detector for Students")
st.caption("Advanced data engine using structural JSON validations to assess media credibility for digital students.")

# Dynamic routing using clean UI tabs
tab1, tab2, tab3 = st.tabs(["📝 Paste Raw Text", "📸 Upload Verification Screenshot", "🔗 Scan URL"])
content_payload = None
run_requested = False

with tab1:
    with st.form("text_analysis_form", clear_on_submit=False):
        text_input = st.text_area("Paste Article Paragraphs:", height=200, placeholder="Paste your article text here...")
        # st.text("Eg. BREAKING UNFILTERED NEWS: A leaked internal memo from a top-secret global health coalition confirms that common household Wi-Fi routers are actively transmitting alpha-wave pulses designed to alter human sleep cycles and induce massive sugar cravings. This is why obesity rates have spiked by exactly 400% since 5G towers were deployed globally. The mainstream media refuses to cover this because they are funded by major telecom conglomerates. Independent researchers who tried to publish the truth have had their domains seized overnight. Do not trust your router—turn it off before they control your deep sleep completely! Pass this on before it gets taken down!")
        run_requested = st.form_submit_button("Execute Verification Framework Run", type="primary")
        if run_requested and text_input:
            content_payload = text_input

with tab2:
    with st.form("image_analysis_form", clear_on_submit=False):
        uploaded_image = st.file_uploader("Upload Verification Screenshot", type=["png", "jpg", "jpeg"])
        image_submit = st.form_submit_button("Execute Verification Framework Run", type="primary")
        if image_submit and uploaded_image:
            try:
                content_payload = ImageProcessor.process_image_bytes(uploaded_image)
                st.image(content_payload, caption="Uploaded Ingestion Payload", width=400)
            except Exception as e:
                st.error(str(e))

with tab3:
    with st.form("url_analysis_form", clear_on_submit=False):
        url_input = st.text_input("Analyze Article Link:", placeholder="https://example.com/article")
        st.text("Eg. https://www.ankus.dev/eduverify-detector/fake-news-test.html")
        url_submit = st.form_submit_button("Execute Verification Framework Run", type="primary")
        if url_submit and url_input:
            with st.spinner("Scraping clean article body..."):
                try:
                    content_payload = WebScraper.extract_article_text(url_input)
                    st.success("Successfully scraped core content blocks!")
                except Exception as e:
                    st.error(str(e))

# Primary Processing Layer Trigger
if content_payload:
    with st.spinner("Executing Deep Structural Analysis ..."):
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