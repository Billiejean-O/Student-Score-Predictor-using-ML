import streamlit as sl
import numpy as np
import joblib
import warnings
warnings.filterwarnings("ignore")

model = joblib.load("best_model.pkl")

sl.title("STUDENT EXAM SCORE PREDICTOR")


#Create variables in the order you trained your model 
#study_hours_per_day	
#attendance_percentage
#mental_health_rating
#sleep_hours	
#part_time_job
#exam_score


study_hours = sl.slider("Study Hours per Day (0-720 minutes = 12 hours)", 0, 720, 120, step = 1, key = "study_hours_slider")

js_code = """
<script>
    const slider = document.querySelector('input[type="range"][id*="study_hours_slider"]');
    if (slider) {
        slider.addEventListener('input', function() {
            const minuteTotal = parseInt(this.value);
            const hours = Math.floor(minuteTotal / 60);
            const minutes = minuteTotal % 60);
            const label = this.closest('.stSlider').querySelector('.stSliderValue');
            if (label) {
                label.textContent = hours + ':' + minutes.toString().padStart(2, '0');
            }
        });
    }
</script>
"""
sl.markdown(js_code, unsafe_allow_html=True)

study_hours_decimal = study_hours_minutes / 60.0

attendance = sl.slider("Attendance Percentage", 0.0, 100.0, 80.0)
mental_health = sl.slider("Mental Health State (1-10)", 1, 10, 2)
sleep_hours = sl.slider("Sleep Hours per Night", 0.0, 12.0, 7.0)
part_time_job = sl.selectbox("Part Time Job?", ["No", "Yes"])


ptj_encoded = 1 if part_time_job == "Yes" else 0

if sl.button ("Predict Exam Score"):
    input_data = np.array([[study_hours, attendance,mental_health, sleep_hours, ptj_encoded]])
    prediction = model.predict(input_data) [0]

    prediction = max(0,min(100, prediction))

    sl.success(f"Predicted Exam Score: {prediction:.2f}")

