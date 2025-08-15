# memory_test_mobile.py

import streamlit as st
import random

st.set_page_config(page_title="Memory Screening Test", layout="centered")

st.title("🧠 Memory Screening Test")

# --- Step 1: User Info ---
age = st.number_input("Enter your age:", min_value=18, max_value=120, value=30)

st.write("Try to memorize the following words. You'll have 3 learning trials and 1 delayed recall.")

# --- Step 2: Word List Setup ---
word_list = ["apple","dog","car","guitar","star","book","chair","flower",
             "shoe","pen","ball","house","tree","cat","moon"]

random.shuffle(word_list)

if "trial" not in st.session_state:
    st.session_state.trial = 1
    st.session_state.recalled = []

# --- Step 3: Learning Trials ---
st.subheader(f"Trial {st.session_state.trial} of 3")
st.write("Memorize these words:")

# Display words in one line for mobile
st.markdown(", ".join(word_list))

recalled_words = st.text_area("Enter the words you remember (comma separated):", height=100)

if st.button("Submit Recall"):
    recalled_words_list = [w.strip().lower() for w in recalled_words.split(",")]
    correct_count = len([w for w in recalled_words_list if w in word_list])
    st.session_state.recalled.append(correct_count)
    
    if st.session_state.trial < 3:
        st.session_state.trial += 1
        st.experimental_rerun()
    else:
        st.session_state.trial += 1
        st.write("✅ All learning trials completed!")
        st.write("After a short break, try delayed recall now.")
        delayed_recall = st.text_area("Delayed Recall: Enter words you remember:", height=100)
        
        if st.button("Submit Delayed Recall"):
            delayed_list = [w.strip().lower() for w in delayed_recall.split(",")]
            delayed_correct = len([w for w in delayed_list if w in word_list])
            
            # --- Step 4: Scoring ---
            total_correct = sum(st.session_state.recalled) + delayed_correct
            avg_score = total_correct / 4  # 3 trials + 1 delayed
            
            # --- Step 5: Age-Adjusted Z-Score (placeholder norms) ---
            mean_score = 10  # Replace with real norms later
            sd_score = 3
            z_score = (avg_score - mean_score)/sd_score
            
            # --- Step 6: Color Flag ---
            if z_score >= -1.0:
                flag = "🟢 Green - Normal"
            elif -1.5 < z_score < -1.0:
                flag = "🟡 Yellow - Borderline"
            else:
                flag = "🔴 Red - Possible Impairment"
            
            st.subheader("📊 Results")
            st.write(f"Average correct per trial (including delayed): {avg_score:.1f}")
            st.write(f"Age-adjusted z-score: {z_score:.2f}")
            st.write(f"Memory Screening Flag: {flag}")
            st.write("**Note:** This is a screening tool only. Abnormal results should be reviewed by a healthcare provider.")
