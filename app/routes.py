from flask import (
    Blueprint,
    render_template,
    request
)

import os


from app import db
from app.models import Resume


from app.utils.parser import (
    extract_text_from_pdf,
    extract_name,
    extract_email,
    extract_phone,
    extract_skills,
    extract_education
)


main = Blueprint(
    "main",
    __name__
)


# ---------------- UPLOAD RESUME ----------------

@main.route("/", methods=["GET", "POST"])
def home():


    if request.method == "POST":


        file = request.files["resume"]


        if file:


            filepath = os.path.join(
                "uploads",
                file.filename
            )


            file.save(filepath)


            # Extract resume text

            text = extract_text_from_pdf(
                filepath
            )


            # Extract details

            name = extract_name(text)

            email = extract_email(text)

            phone = extract_phone(text)

            skills = extract_skills(text)

            education = extract_education(text)



            skills_text = ", ".join(
                skill.capitalize()
                for skill in skills
            )


            education_text = "\n".join(
                education
            )



            # -------- PREVENT DUPLICATES --------

            existing_resume = Resume.query.filter_by(
                email=email
            ).first()



            if existing_resume is None:


                resume = Resume(

                    name=name,

                    email=email,

                    phone=phone,

                    skills=skills_text,

                    education=education_text,

                    filename=file.filename

                )


                db.session.add(
                    resume
                )


                db.session.commit()



            return f"""

            <h2>Resume Details</h2>


            <b>Name:</b> {name}

            <br><br>


            <b>Email:</b> {email}

            <br><br>


            <b>Phone:</b> {phone}

            <br><br>


            <b>Skills:</b> {skills_text}

            <br><br>


            <b>Education:</b><br>

            {education_text}


            <br><br>


            <h3>
            Saved Successfully ✅
            </h3>


            <a href="/search">
            Search Candidates
            </a>

            """


    return render_template(
        "index.html"
    )



# ---------------- SEARCH RESUMES ----------------


@main.route("/search", methods=["GET", "POST"])
def search():


    results = []


    if request.method == "POST":


        keyword = request.form[
            "keyword"
        ]


        results = Resume.query.filter(

            Resume.skills.ilike(
                f"%{keyword}%"
            )

            |

            Resume.name.ilike(
                f"%{keyword}%"
            )

            |

            Resume.education.ilike(
                f"%{keyword}%"
            )


        ).all()



    return render_template(

        "search.html",

        results=results
    )