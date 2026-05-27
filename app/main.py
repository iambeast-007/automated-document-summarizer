import streamlit as st
import os, time
from services.pdf_extractor import extract_text_from_pdf
from services.text_chunker import chunk_text
from services.groq_summarizer import generate_summary
from services.gemini_vision import summarize_image

st.set_page_config(page_title = "Document Summarizer", layout = "centered")

st.title("Automated Document Summarizer")
st.write("AI-Powered PDF Summarization App")

uploaded_file = st.file_uploader(
  "Upload a PDF document to summarize",
  type = ["pdf"]
)

if uploaded_file is not None:
  if st.button("Process"):  
    os.makedirs("data", exist_ok = True)
    
    file_path = os.path.join("data", uploaded_file.name)
    
    with open(file_path, "wb") as f:
      f.write(uploaded_file.getbuffer())

    st.success(f"File {uploaded_file.name} uploaded successfully!")
    
    pdf_result = extract_text_from_pdf(file_path)
    
    start_time = time.time()
    
    
    with st.spinner("Generating summary..."):
      
      #==========================
      # Scanned/Image PDF route
      #==========================
      if pdf_result["is_scanned"]:
        st.warning(
          "This appears to be a scanned PDF. Using Gemini Vision for summarization."
        )
        final_summary = summarize_image(file_path)
      
      # =========================
      # Normal Text PDF Route
      # =========================  
      else:
        text = pdf_result["text"]
      
        chunks = chunk_text(text)
        
        all_summaries = []
        progress_bar = st.progress(0)
        status_text = st.empty()
        for index, chunk in enumerate(chunks):
          
          status_text.text(
            f"Processing chunk {index + 1} of {len(chunks)}"
          )
          progress_bar.progress((index + 1) / len(chunks))

          summary = generate_summary(chunk)
          all_summaries.append(summary)

        final_summary = "\n".join(all_summaries)
    

    # ==============================================================================
    # Clean up the summary by removing markdown code block markers and HTML comments
    # ==============================================================================
    final_summary = (
    final_summary
    .replace("```html", "")
    .replace("```", "")
    .replace("<!--", "")
    .replace("-->", "")
    .strip()
    )
    
    end_time = time.time()
    
    st.success(f"Summary generated in {end_time - start_time:.2f} seconds!")
    st.write("## Document Summary")
    
    # ======================================================================
    # Render the summary inside a styled container with a dark background
    # ======================================================================
    
    st.markdown(
        f"""
        <div style="
            padding: 20px;
            border-radius: 12px;
            background-color: #1e1e1e;
            border: 1px solid #444;
            max-height: 700px;
            overflow-y: auto;
        ">
            {final_summary}
        </div>
        """,
        unsafe_allow_html=True
    )