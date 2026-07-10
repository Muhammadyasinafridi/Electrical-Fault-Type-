from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Load your trained Decision Tree model
model = joblib.load('decision_tree_fault_model.pkl')

FAULT_CLASSES = {
    0: "No Fault ✅",
    1: "Line-to-Ground Fault (LG) ⚠️",
    2: "Line-to-Line Fault (LL) ⚠️",
    3: "Double Line-to-Ground Fault (LLG) ⚠️"
}

@app.route('/')
def home():
    return render_template('index.html', result=None)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # 1. Extract the 6 raw phase values from the UI form
        va = float(request.form['va'])
        vb = float(request.form['vb'])
        vc = float(request.form['vc'])
        
        ia = float(request.form['ia'])
        ib = float(request.form['ib'])
        ic = float(request.form['ic'])
        
        # 2. Automated Feature Engineering
        vab = va - vb
        vbc = vb - vc
        vca = vc - va
        
        iab = ia - ib
        ibc = ib - ic
        ica = ic - ia
        
        i0 = ia + ib + ic
        
        # 3. Structure the DataFrame in your EXACT feature_columns order!
        input_data = pd.DataFrame([{
            'Va': va, 'Vb': vb, 'Vc': vc,
            'Ia': ia, 'Ib': ib, 'Ic': ic,
            'Vab': vab, 'Vbc': vbc, 'Vca': vca,
            'Iab': iab, 'Ibc': ibc, 'Ica': ica,
            'I0': i0
        }])
        
        # 4. Model Inference
        pred_class = model.predict(input_data)[0]
        result_text = FAULT_CLASSES.get(pred_class, "Unknown State")
        
        # 5. REMAIN ON THE SAME PAGE: Re-render index.html with the prediction attached!
        return render_template('index.html', result=result_text, 
                               va=va, vb=vb, vc=vc, ia=ia, ib=ib, ic=ic)
        
    except Exception as e:
        error_text = f"An error occurred: {str(e)}"
        return render_template('index.html', result=error_text)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
