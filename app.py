# import necessary libraries
from flask import Flask, request, render_template
import plotly.graph_objs as go

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('chart.html')


@app.route('/line-chart', methods=['POST'])
def line_chart():
    months_raw = request.form.get('months', '').strip()
    sales_raw = request.form.get('sales', '').strip()

    if not months_raw:
        months_raw = 'January, February, March, April, May'
    if not sales_raw:
        sales_raw = '120, 150, 170, 200, 250'

    # Process input into lists
    months = [m.strip() for m in months_raw.split(',')]
    sales = [int(s.strip()) for s in sales_raw.split(',')]

    # Create line chart
    fig = go.Figure(data=[go.Scatter(x=months, y=sales, mode='lines+markers', name="Sales")])
    fig.update_layout(
        title={'text': 'Monthly Sales (Line Chart)', 'x': 0.5, 'xanchor': 'center'},
        xaxis_title='Month',
        yaxis_title='Sales Amount ($)'
    )

    plotly_chart = fig.to_html(full_html=False, include_plotlyjs='cdn')
    return render_template('chart.html', title='Line Chart', plotly_chart=plotly_chart)


@app.route('/dot-plot', methods=['POST'])
def dot_plot():
    students_raw = request.form.get('students', '').strip()
    scores_raw = request.form.get('scores', '').strip()

    if not students_raw:
        students_raw = 'Alice, Bob, Charlie, Diana, Ethan'
    if not scores_raw:
        scores_raw = '85, 92, 78, 88, 95'

    # Process input into lists
    students = [s.strip() for s in students_raw.split(',')]
    scores = [int(v.strip()) for v in scores_raw.split(',')]

    # Create dot plot (scatter)
    fig = go.Figure(data=[go.Scatter(x=students, y=scores, mode='markers', marker=dict(size=12, color='blue'), name="Scores")])
    fig.update_layout(
        title={'text': 'Student Exam Scores (Dot Plot)', 'x': 0.5, 'xanchor': 'center'},
        xaxis_title='Student',
        yaxis_title='Score (%)'
    )

    plotly_chart = fig.to_html(full_html=False, include_plotlyjs='cdn')
    return render_template('chart.html', title='Dot Plot', plotly_chart=plotly_chart)


if __name__ == '__main__':
    app.run(debug=True, port=3001)
