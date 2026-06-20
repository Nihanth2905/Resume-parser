Automated Resume Parser :
The Automated Resume Parser is an NLP-based web application designed to simplify the recruitment process by automatically extracting important information from candidate resumes. The system allows users to upload resumes in PDF format and processes the document to identify and categorize candidate details such as name, email address, phone number, technical skills, and educational information.

The application is developed using Python with Flask as the backend framework. PDFPlumber is used to extract text data from resume documents, while spaCy Natural Language Processing techniques are used to analyze and identify meaningful information from the extracted text. The parsed information is organized into a structured format for easy access and management.

The extracted candidate details are stored in a PostgreSQL database using SQLAlchemy, allowing the information to be saved permanently and retrieved whenever required. A search functionality is implemented to filter candidates based on skills, education, or other stored information, making the resume screening process faster and more efficient.

This project demonstrates the use of Natural Language Processing, database management, and web development concepts to build an automated solution that reduces manual resume analysis and improves candidate information management.
