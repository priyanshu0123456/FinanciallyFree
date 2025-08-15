#  Vahan Dashboard: An Investor's View

This project is a simple, interactive dashboard built with **Python**
and **Streamlit** to help analyze vehicle registration data.\
It's designed to give you a clear view of key trends --- just like an
investor would want.

------------------------------------------------------------------------

##  How to Set Up the Dashboard

Follow these steps to get the dashboard working on your computer.

### **Step 1: Install Python**

Make sure you have **Python 3.7+** installed.\
Check your version:

``` bash
python --version
```

### **Step 2: Create the Dashboard File**

Create a file named **`app.py`** and copy the complete Python dashboard
code into it.

### **Step 3: Install Dependencies**

Run this command in your terminal:

``` bash
pip install streamlit pandas plotly numpy
```

### **Step 4: Run the Dashboard**

Navigate to the folder where `app.py` is saved and run:

``` bash
streamlit run app.py
```

Your browser will open and show the dashboard.

------------------------------------------------------------------------

##  About the Data

Since we cannot use live data from the official Vahan website, this
project uses **synthetic (fake) data**.

-   **Fake Data:** Generated within the code to mimic real-world vehicle
    registration patterns.
-   **Historical Data Included:** Enables **YoY** (Year-over-Year) and
    **QoQ** (Quarter-over-Quarter) growth insights.

------------------------------------------------------------------------

##  Future Enhancements

-   **Use Real-Time Data:** Connect to actual APIs for live stats.
-   **Add More Filters:** Filter by models, city, or state.
-   **Show Data on a Map:** Visualize registrations region-wise on an
    India map.
-   **Predict Future Trends:** Use AI/ML to forecast numbers.
-   **UI Improvements:** Better colors, fonts, and layouts.

------------------------------------------------------------------------

##  Tech Stack

-   **Python**
-   **Streamlit**
-   **Pandas**
-   **Plotly**
-   **NumPy**

------------------------------------------------------------------------

##  License

This project is released under the **MIT License**.
