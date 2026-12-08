🎯 AI INTERVIEW ARENA 
(Live Demo: https://ai-interview-performance-analyzer-fllcapphnr5p2xxkfpjai4a.streamlit.app/)

AI-Powered Interview Practice & Performance Analyzer

Practice smarter. Understand your answers. Track your progress.

AI Interview Arena is an interactive interview preparation application built with Python and Streamlit. It uses Natural Language Processing (NLP) techniques to evaluate interview answers, measure answer quality, and provide instant performance feedback.

Instead of simply checking whether an answer is correct, the application analyses keyword coverage, textual similarity, and semantic similarity to give users a more detailed understanding of their responses.

---

✨ What Makes This Project Interesting?

🧠 1. Multi-Layer NLP Answer Evaluation

Every submitted answer is evaluated through three components:

- Keyword Coverage: Checks whether important concepts and keywords are included.
- TF-IDF Similarity: Measures textual similarity between the submitted answer and the expected answer.
- Semantic Similarity: Evaluates how closely the meaning of the submitted answer matches the expected answer.

📊 2. Weighted Performance Scoring

The application combines the three evaluation components into one final score.

Evaluation Component| Weight
Keyword Coverage| 30%
TF-IDF Similarity| 20%
Semantic Similarity| 50%

Final Score Formula:

"Final Score = (Keyword × 0.30) + (TF-IDF × 0.20) + (Semantic × 0.50)"

The dashboard displays individual scores and an overall performance indicator.

🎮 3. Three-Round Interview Challenge

Make interview preparation more engaging with a three-round practice challenge.

- 10 questions per round.
- Questions already attempted are not repeated within the same round.
- Performance is tracked across rounds.
- Round averages can be compared and ranked from highest to lowest.

📝 4. Answer History

Keep track of previous interview attempts and review answers and scores to understand performance over time.

🎙️ 5. Voice-to-Text Input

Use voice input to enter interview answers instead of typing them manually.

💡 6. Instant Feedback & Expected Answers

Get feedback based on answer similarity, identify missing or detected keywords, and view expected answers for comparison.

---

🎨 Interface & User Experience

The application features a custom-designed, deep-blue gaming-inspired interface.

- Animated dartboard concept.
- Interactive visual elements.
- Glowing buttons and custom styling.
- Score metrics and progress indicators.
- A dedicated NLP analysis section.

The goal is to make interview practice feel more interactive and engaging.


---
### Main Dashboard

![AI Interview Arena Dashboard](screenshots/dashboard.png)

### NLP Analysis
![NLP Analysis](screenshots/nlp_analysis.png)

### Round Performance
![Round Challenge](screenshots/round_challenge.png)

---

🛠️ Tech Stack

- Python – Core programming language
- Streamlit – Interactive web application
- Pandas – Data handling
- Matplotlib - Performance trend visualization and charts
- Scikit-learn – TF-IDF and text similarity
- NLP – Text analysis and answer evaluation
- HTML & CSS – Custom interface and animations

---

📁 Project Structure

AI_Interview_Performance_Analyzer/
│
├── app.py
│
├── src/
│   └── analyzer.py
│
├── data/
│   └── interview_questions.csv
│
├── README.md
└── requirements.txt

---

🚀 Run Locally

1. Clone the repository

git clone https://github.com/yushi-tech11/AI_Interview_Performance_Analyzer.git

2. Open the project folder

cd AI_Interview_Performance_Analyzer

3. Install dependencies

pip install -r requirements.txt

4. Launch the application

streamlit run app.py

---

🎯 Project Objective

The main objective of AI Interview Arena is to create an interactive interview preparation tool that goes beyond basic answer checking.

By combining NLP-based evaluation, weighted scoring, instant feedback, and multi-round performance tracking, the application helps users practise answering interview questions and better understand their performance.

🔮 Future Enhancements

- More interview categories and difficulty levels.
- Advanced semantic evaluation.
- Personalized improvement recommendations.
- Detailed performance analytics and visual reports.

---

👩‍💻 Author

Ayushi

GitHub: "yushi-tech11" (https://github.com/yushi-tech11)

Built as a hands-on project to explore Python, NLP, and interactive application development.
