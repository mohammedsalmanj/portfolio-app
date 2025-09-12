from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    topics = {
        "Site Reliability Engineering (SRE)": "Combines software engineering and systems engineering to build reliable, scalable systems.",
        "Observability": "Collecting metrics, logs, and traces so you can understand and debug systems.",
        "SLIs & SLOs": "Service Level Indicators and Objectives — measurable reliability targets to guide operations.",
        "Incident Response": "Detect, contain, learn. Fast detection + good postmortems = fewer repeated failures.",
        "Automation": "Remove manual toil with CI/CD, infra as code, runbooks and automation.",
        "Chaos Engineering": "Proactively test failures to improve resilience."
    }
    return render_template("index.html", topics=topics)

@app.route("/api/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
