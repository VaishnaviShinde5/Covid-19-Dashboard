import streamlit as st 
import main.home
import main.world
import main.countrywise
import main.vaccinate
import main.forecast


MAIN = {
    "Home": main.home,
    "Worldwide": main.world,
    "Countrywise": main.countrywise,
    "Covid 19 Forecast": main.forecast,
    "Vaccination Analysis": main.vaccinate,
}


def main():
    menu = st.sidebar.title("Menu")
    choice = st.sidebar.radio("Navigate", list(MAIN.keys()))
    MAIN[choice].main()
    st.sidebar.markdown(''' 
    This web application provides a holistic analysis of covid 19 cases around the world.
    Select the different options to vary the visualization.
    All the Charts are interactive. 
  ''')  

if __name__ == "__main__":
    main()

