import re
import pdfplumber
import spacy


# Load spaCy model
nlp = spacy.load("en_core_web_sm")


# ---------------- PDF TEXT EXTRACTION ----------------

def extract_text_from_pdf(file_path):

    text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# ---------------- NAME EXTRACTION ----------------

def extract_name(text):

    doc = nlp(text)

    for entity in doc.ents:

        if entity.label_ == "PERSON":

            return entity.text

    return "Not Found"


# ---------------- EMAIL EXTRACTION ----------------

def extract_email(text):

    pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

    result = re.findall(
        pattern,
        text
    )

    if result:
        return result[0]

    return "Not Found"


# ---------------- PHONE EXTRACTION ----------------

def extract_phone(text):

    pattern = r"\+?\d[\d\s-]{8,}\d"

    result = re.findall(
        pattern,
        text
    )

    if result:
        return result[0]

    return "Not Found"


# ---------------- SKILLS EXTRACTION ----------------

def extract_skills(text):

    skills_database = [

        "python",
        "java",
        "c++",
        "javascript",

        "html",
        "css",
        "react",
        "node",

        "flask",
        "django",

        "sql",
        "mysql",
        "postgresql",
        "mongodb",

        "machine learning",
        "deep learning",
        "artificial intelligence",
        "ai",

        "data science",
        "pandas",
        "numpy",

        "git",
        "github",

        "docker",
        "aws"
    ]


    found_skills = []

    text = text.lower()


    for skill in skills_database:

        if skill in text:

            found_skills.append(
                skill
            )


    return found_skills


# ---------------- EDUCATION EXTRACTION ----------------

def extract_education(text):

    education_keywords = [

        "b.tech",
        "bachelor",
        "engineering",
        "computer science",
        "degree",

        "m.tech",
        "master",

        "university",
        "college"
    ]


    education = []

    text_lower = text.lower()


    lines = text.split("\n")


    for line in lines:

        for keyword in education_keywords:

            if keyword in line.lower():

                education.append(
                    line.strip()
                )


    if education:

        return education


    return ["Not Found"]