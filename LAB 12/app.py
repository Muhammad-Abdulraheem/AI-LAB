from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('model.pkl')

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    error = None

    if request.method == 'POST':
        try:
            sepal_length = float(request.form['sepal_length'])
            sepal_width = float(request.form['sepal_width'])
            petal_length = float(request.form['petal_length'])
            petal_width = float(request.form['petal_width'])

            if sepal_length <= 0 or sepal_width <= 0 or petal_length <= 0 or petal_width <= 0:
                error = 'All values must be positive numbers.'
            else:
                features = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
                result = model.predict(features)[0]
                prediction = f'Predicted Species (model estimate): {result}'
        except ValueError:
            error = 'Please enter valid numeric values for all fields.'

    return render_template('index.html', prediction=prediction, error=error)

if __name__ == '__main__':
    app.run(debug=True)