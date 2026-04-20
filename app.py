from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

jobs = []
applications = []

# 🔹 UI ROUTE (this shows your website)
@app.route('/')
def home():
    return render_template('index.html')


# 🔹 ADD JOB
@app.route('/jobs', methods=['POST'])
def add_job():
    data = request.json
    job = {
        "id": len(jobs) + 1,
        "title": data["title"],
        "company": data["company"]
    }
    jobs.append(job)
    return jsonify(job), 201


# 🔹 GET JOBS
@app.route('/jobs', methods=['GET'])
def get_jobs():
    return jsonify(jobs)


# 🔹 APPLY TO JOB
@app.route('/apply', methods=['POST'])
def apply():
    data = request.json
    application = {
        "job_id": data["job_id"],
        "name": data["name"]
    }
    applications.append(application)
    return jsonify(application), 201


if __name__ == '__main__':
    app.run(debug=True)