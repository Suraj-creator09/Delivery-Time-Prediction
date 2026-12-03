# 🚚 SmartDeliver – Delivery Time Prediction System

SmartDeliver is a machine learning-based web application that predicts estimated delivery time based on delivery distance, area, weather conditions, vehicle type, and preparation time.

The project uses **Linear Regression** to predict delivery time and **Streamlit** to provide a simple and interactive user interface.

## ✨ Features

- **Delivery Time Prediction:** Predicts estimated delivery time using machine learning.
- **Interactive Dashboard:** Displays important delivery statistics.
- **Model Performance:** Shows Mean Absolute Error (MAE) and R² Score.
- **Distance Analysis:** Visualizes the relationship between delivery distance and delivery time using a line graph.
- **Area Analysis:** Displays average delivery time by area using a horizontal bar graph.
- **Simple User Interface:** Easy-to-use dashboard and prediction page.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Processing |
| Scikit-learn | Machine Learning |
| Linear Regression | Prediction Algorithm |
| Streamlit | Web Application UI |
| Matplotlib | Data Visualization |

## 📂 Project Structure

```text
SmartDeliver/
│
├── app.py              # Streamlit user interface
├── model.py            # Data processing and model training
├── DTP_dataset.csv     # Dataset
```

## 📊 Dataset Information

The dataset contains delivery-related information used to train the machine learning model.

**Input Features:**
- Distance_km
- Area
- Weather
- Vehicle_Type
- Preparation_Time_min

**Target Variable:**
- Delivery_Time_min

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/SmartDeliver.git
```

### 2. Open the Project Folder

```bash
cd SmartDeliver
```

### 3. Install Required Libraries

```bash
pip install streamlit pandas matplotlib scikit-learn
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 🧠 Machine Learning Workflow

1. Load the delivery dataset.
2. Clean missing and duplicate records.
3. Separate input features and target variable.
4. Convert categorical data into numerical values using One-Hot Encoding.
5. Split the dataset into training and testing sets (80:20).
6. Train the Linear Regression model.
7. Evaluate model performance using MAE and R² Score.
8. Predict delivery time based on user inputs.

## 📈 Model Evaluation

The model performance is evaluated using:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted delivery times. Lower values are better.
- **R² Score:** Measures how well the model explains variations in delivery time. Values closer to 1 generally indicate a better fit.

Actual evaluation results depend on the dataset and model training.

## 🚀 Future Improvements

- Add more delivery-related features.
- Improve prediction accuracy using additional machine learning algorithms.
- Add real-time traffic information.
- Deploy the application online.
- Improve dashboard visualizations.

## 👨‍💻 Project Information

**Project Name:** SmartDeliver – Delivery Time Prediction System

**Project Type:** Machine Learning / Python Project

**Algorithm:** Linear Regression

**Application:** Streamlit Web Application

---

⭐ If you find this project useful, consider giving the repository a star!
