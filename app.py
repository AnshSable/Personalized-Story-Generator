import streamlit as st
import google.generativeai as genai

# 🔹 Configure Gemini
genai.configure(api_key="")

st.set_page_config(page_title="Children's Story Generator", page_icon="📚")
st.title("📚 Personalized Children’s Storybook Generator")

# User Inputs
name = st.text_input("Child's Name")
age = st.number_input("Child's Age", min_value=1, max_value=12, step=1)
favorite_animal = st.text_input("Favorite Animal")
favorite_activity = st.text_input("Favorite Activity")
favorite_place = st.text_input("Favorite Place to Visit")

if st.button("✨ Generate Storybook"):
    with st.spinner("Creating your magical story..."):
        # 🔹 Generate Story
        story_prompt = f"""
        Write a short, cheerful children's story (8-10 sentences) for a child named {name}, age {age}.
        The story should include a {favorite_animal} who loves {favorite_activity}, 
        and the adventure should take place in {favorite_place}.
        Use simple, imaginative, and fun language suitable for children.
        """

        story_model = genai.GenerativeModel("gemini-1.5-flash")
        story_response = story_model.generate_content(story_prompt)
        story_text = story_response.text

        st.subheader("📖 Your Personalized Story")
        st.write(story_text)

        # 🔹 Generate Illustration
        image_prompt = f"A cute cartoon-style {favorite_animal} {favorite_activity} in {favorite_place}, colorful and fun."
        image_model = genai.GenerativeModel("gemini-1.5-pro-vision")
        image_response = image_model.generate_content(image_prompt)

        try:
            st.image(image_response.data, caption="🎨 Illustration", use_container_width=True)
        except:
            st.warning("⚠️ Image generation not supported with this Gemini version. Showing text only.")
