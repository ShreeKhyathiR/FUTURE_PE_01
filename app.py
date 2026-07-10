import streamlit as st

st.markdown("""
<style>
    /* Main app background */
    .stApp {
        background-color: #FAF7F5;
    }

    /* Main title */
    h1 {
        color: #7A5C7A;
        text-align: center;
        font-weight: 700;
    }

    /* Section headings */
    h2, h3 {
        color: #8B6F8B;
    }

    /* Buttons */
    .stButton > button {
        background-color: #BFA2DB;
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        transition: 0.3s;
    }

    .stButton > button:hover {
        background-color: #A57CC1;
        color: white;
    }

    /* Input fields */
    .stTextInput input,
    .stTextArea textarea {
        border-radius: 10px;
        border: 1px solid #DCCED7;
        background-color: #FFFDFC;
    }

    /* Select boxes */
    .stSelectbox div[data-baseweb="select"] {
        border-radius: 10px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #F4ECEF;
    }

    /* Footer text */
    .stCaption {
        color: #7D6A7D;
    }

    /* Expander */
    .streamlit-expanderHeader {
        color: #7A5C7A;
        font-weight: 600;
    } 
</style>
""", unsafe_allow_html=True)

from generator import generate_content
from prompts import create_prompt

st.set_page_config(page_title="Website Copy Generator")
st.sidebar.title("About")

st.sidebar.info(
    """
    This AI tool generates professional website copy for local businesses.

    Features:
    - Homepage Copy
    - Services Page
    - CTA Generation
    - Tone Adaptation
    """
)

st.title("AI Website Copy Generator for Local Businesses")
st.write(
    "Generate professional website copy for local businesses using AI."
)
st.markdown("""
### Example
**Business Name:** GlowUp Salon  
**Location:** Mysore  
**Services:** Haircut, Facial, Bridal Makeup  
""")

name = st.text_input("Business Name")
location = st.text_input("Location")

business_type = st.selectbox(
    "Business Type",
    [
        "Salon",
        "Cafe",
        "Restaurant",
        "Clinic",
        "Diagnostic Center",
        "Coaching Center",
        "Digital Agency",
        "Freelancer",
        "Gym",
        "Spa"
    ]
)

services = st.text_area(
    "Services (one per line)"
)

tone = st.selectbox(
    "Tone",
    [
        "Friendly",
        "Professional",
        "Confident",
        "Elegant",
        "Luxury",
        "Warm",
        "Minimalist"
    ]
)

if st.button("Generate Website Copy"):

    if not name or not location or not services:
        st.error("Please fill in all fields.")
    else:
        with st.spinner("Generating content..."):
            
            prompt = create_prompt(
                name,
                location,
                business_type,
                services,
                tone
            )
            
            result = generate_content(prompt)
            
        with st.expander("Generated Website Copy", expanded=True):
            st.markdown(result)
            
            st.download_button(
                label="Download Website Copy",
                data=result,
                file_name=f"{name}_website_copy.txt",
                mime="text/plain"
            )

            st.caption("Built using Streamlit and AI")