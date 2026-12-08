
import streamlit as st

A = "abcdefghijklmnopqrstuvwxyzäöü"
consonants = "bcdfghjklmnpqrstvwxyz"
vowels = "aeiouäöü"

st.title("Text Analyzer")
st.write("Analyze letters, vowels and consonants!")

word = st.text_area("Enter your text:", key="word")

choice = st.selectbox(
    "What do you want to count?",
    ["letters", "consonants", "vowels", "all"]
)

letter = ""

if choice in ["letters", "all"]:
    letter = st.text_input("Enter an individual letter:", key="letter")

if st.button("Analyze"):

    word = word.lower()

    AB = sum(1 for char in word if char in A)
    AK = sum(1 for char in word if char in consonants)
    AV = sum(1 for char in word if char in vowels)

    if choice == "letters":
        st.write("Total letters:", AB)

        if letter:
            B = word.count(letter.lower())
            PR = B / AB * 100 if AB else 0
            st.write("Amount:", B)
            st.write("Percentage:", round(PR, 2), "%")

    elif choice == "consonants":
        st.write("Amount of consonants:", AK)

    elif choice == "vowels":
        st.write("Amount of vowels:", AV)

    elif choice == "all":
        st.write("Amount of vowels:", AV)
        st.write("Amount of consonants:", AK)
        st.write("Total letters:", AB)

        if letter:
            B = word.count(letter.lower())
            PR = B / AB * 100 if AB else 0
            st.write("Amount of", letter, ":", B)
            st.write("Percentage:", round(PR, 2), "%")
