from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)
model = joblib.load('best_model.pkl')

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    error = None

    if request.method == 'POST':
        try:
            pclass = int(request.form['Pclass'])
            sex = request.form['Sex']
            age = float(request.form['Age'])
            sibsp = int(request.form['SibSp'])
            parch = int(request.form['Parch'])
            fare = float(request.form['Fare'])
            embarked = request.form['Embarked']

            if age < 0 or fare < 0 or sibsp < 0 or parch < 0:
                error = 'Age, Fare, SibSp, and Parch cannot be negative.'
            elif pclass not in [1, 2, 3]:
                error = 'Pclass must be 1, 2, or 3.'
            else:
                input_df = pd.DataFrame([{
                    'Pclass': pclass,
                    'Sex': sex,
                    'Age': age,
                    'SibSp': sibsp,
                    'Parch': parch,
                    'Fare': fare,
                    'Embarked': embarked
                }])
                result = model.predict(input_df)[0]
                label = 'Survived (1)' if result == 1 else 'Did Not Survive (0)'
                prediction = f'Model Estimate: {label}'
        except ValueError:
            error = 'Please enter valid numeric values.'

    return render_template('index.html', prediction=prediction, error=error)

if __name__ == '__main__':
    app.run(debug=True)