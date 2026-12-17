
import streamlit as st

st.set_page_config(page_title="Calculator", page_icon="🧮")

st.title("🧮 Simple Calculator")

# Initialize session state
if "display" not in st.session_state:
    st.session_state.display = "0"

if "first_number" not in st.session_state:
    st.session_state.first_number = None

if "operator" not in st.session_state:
    st.session_state.operator = None

# Button functions
def press(value):
    if value == "C":
        st.session_state.display = "0"
        st.session_state.first_number = None
        st.session_state.operator = None

    elif value in ["+", "-", "*", "/"]:
        st.session_state.first_number = float(st.session_state.display)
        st.session_state.operator = value
        st.session_state.display = "0"

    elif value == "=":
        if st.session_state.operator is not None:
            a = st.session_state.first_number
            b = float(st.session_state.display)
            op = st.session_state.operator

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                if b == 0:
                    st.session_state.display = "Error"
                    st.session_state.operator = None
                    return
                result = a / b

            st.session_state.display = str(result)
            st.session_state.operator = None

    else:
        if st.session_state.display == "0" or st.session_state.display == "Error":
            st.session_state.display = value
        else:
            st.session_state.display += value

# Display
st.text_input(
    "Display",
    value=st.session_state.display,
    disabled=True
)

# Calculator buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

for row in buttons:
    cols = st.columns(4)

    for i, button in enumerate(row):
        if cols[i].button(button, use_container_width=True):
            press(button)
            st.rerun()
