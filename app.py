import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Ninjastic User Posts", layout="wide")

st.title("🔎 Ninjastic User Posts Viewer")

username = st.text_input("Enter Bitcointalk Username:")

if username:
    url = f"https://api.ninjastic.space/posts?user={username}"
    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()

            if len(data) == 0:
                st.warning("No posts found for this user.")
            else:
                # Put results into a dataframe for nice display
                df = pd.DataFrame(data)
                # Keep only some useful columns if they exist
                cols_to_show = [col for col in ["post_id", "topic_id", "board_id", "created_at", "content"] if col in df.columns]
                st.dataframe(df[cols_to_show], use_container_width=True)

        else:
            st.error(f"API error: {response.status_code}")

    except Exception as e:
        st.error(f"Error fetching data: {e}")
