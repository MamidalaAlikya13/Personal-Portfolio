from flask import Flask, render_template

app = Flask(__name__)

CERTIFICATES = {
    "nptel_java": "Programming in Java - NPTEL",
    "paper_publication": "Research Paper Publication",
    "llm_young_developers": "LLM For Young Developers",
    "ibm_design_thinking": "IBM Design Thinking Practitioner",
    "deloitte_data_analytics": "Deloitte Data Analytics",
    "ai_skills_passport": "AI Skills Passport",
    "genai_studio": "Introduction to Generative AI Studio",
    "data_structures_c": "Fundamentals of Data Structures in C",
    "aws_data_engineering": "AWS Data Engineering Internship",
    "android_developer": "Android Developer Internship",
    "java_fullstack": "Java Full Stack Internship",
    "blockchain": "Blockchain Technology Internship",
    "workshop": "Web Application Development Workshop"
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/certificate/<name>")
def certificate(name):
    title = CERTIFICATES.get(name, "Certificate")
    image = f"/static/certificates/{name}.jpg"

    return render_template(
        "certificate.html",
        title=title,
        image=image
    )


if __name__ == "__main__":
    app.run(debug=True)