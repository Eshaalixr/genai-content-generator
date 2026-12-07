import streamlit as st
from google import genai
from google.genai import types
from pydantic import BaseModel
import json

class MarketingContent(BaseModel):
    headline: str
    main_content: str
    hashtags_or_cta: list[str]
    tone_used: str

st.set_page_config(page_title="AI Content Generator", page_icon="✍️")
st.title("✍️ AI Marketing Content Generator")
st.write("Reusable Prompt Templates, Few-Shot Examples aur JSON Output ke sath.")

api_key = st.sidebar.text_input("Apni Gemini API Key dalein:", type="password")
st.sidebar.markdown("[Free API Key yahan se lein](https://google.com)")

content_type = st.selectbox("Content ki Qism Chunein:", ["Blog Post", "Social Media Caption", "Marketing Email"])
brand_tone = st.selectbox("Brand Tone Chunein:", ["Professional", "Friendly & Casual", "Witty & Funny", "Urgent / Sales"])
topic = st.text_area("Apna Topic ya Product likhein:", placeholder="Maslan: Organic skincare routine for summer...")

system_instruction = f"""
You are an expert marketing copywriter. Write a {content_type} in a {brand_tone} tone.
Follow these few-shot examples for style:
- Example 1 (Professional): Headline: 'Elevate Your Workflow' | Main: 'Discover seamless productivity...'
- Example 2 (Witty): Headline: 'Coffee Called, It Wants a Raise' | Main: 'Mondays are hard, our app isn't...'
Always return the response strictly in the requested JSON format.
"""

if st.button("Generate Content 🚀"):
    if not api_key:
        st.error("Pehle sidebar mein apni Gemini API key dalein!")
    elif not topic:
        st.warning("Koi topic zaroor likhein!")
    else:
        with st.spinner("Content tayyar ho raha hai..."):
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=f"Create a {content_type} about: {topic}",
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        response_mime_type="application/json",
                        response_schema=MarketingContent,
                    ),
                )
                
                data = json.loads(response.text)
                
                st.subheader("✨ Tayyar Shuda Content:")
                st.markdown(f"### {data['headline']}")
                st.write(data['main_content'])
                st.write("**Hashtags / Call to Action:**", ", ".join(data['hashtags_or_cta']))
                
                with st.expander("Raw JSON Output Dekhein (Assignment Requirement)"):
                    st.json(data)
                    
            except Exception as e:
                st.error(f"Error aa gaya: {e}")
