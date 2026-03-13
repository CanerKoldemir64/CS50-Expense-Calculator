from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    total = 0
    if request.method == 'POST':
        expenses = request.form.getlist('expense')
        total = sum([float(e) for e in expenses if e])
    return f"Total Expenses: {total}"

if __name__ == '__main__':
    app.run(debug=True)