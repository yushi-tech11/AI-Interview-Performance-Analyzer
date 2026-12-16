import streamlit as st
import pandas as pd
import speech_recognition as sr
import io
from src.analyzer import analyze_answer,analyze_full_answer
import matplotlib.pyplot as plt

if "answer_text" not in st.session_state:
    st.session_state.answer_text = ""
    
if "answer_history" not in st.session_state:
    st.session_state.answer_history = []
if "show_history" not in st.session_state:
    st.session_state.show_history = False
if "audio_reset" not in st.session_state:
    st.session_state.audio_reset = 0
  #3 rounds 
if "current_round" not in st.session_state:
    st.session_state.current_round = 1

if "round_scores" not in st.session_state:
    st.session_state.round_scores = []

if "round_answers" not in st.session_state:
    st.session_state.round_answers = {}
    
    #Clear answer function
def clear_answer():
    st.session_state.answer_text = ""
    st.session_state.audio_reset += 1
    st.session_state.analysis_result= None
def restart_app():

    if len(st.session_state.round_answers) == len(df):

        if st.session_state.current_round < 3:

            st.session_state.current_round += 1
            st.session_state.round_answers = {}

            st.session_state.reset_answer = True
            st.session_state.audio_reset += 1
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
# Page settings
st.set_page_config(
    page_title="AI Interview Analyzer",
    page_icon="🎯",
    layout="wide")
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #06152E, #0B2850, #123F70);
    color: #EAF6FF;
}

/* Large centered dartboard */
.stApp::before {
    content: "";
    position: fixed;
    width: 580px;
    height: 580px;
    left: 50%;
    top: 52%;
    transform: translate(-50%, -50%);
    border-radius: 50%;
    z-index: 0;
    pointer-events: none;
    opacity: 0.20;
    animation: boardShake 2.5s ease-in-out infinite;

    background: radial-gradient(circle,
        #F7D64A 0 8%,
        #E53935 9% 18%,
        #EAF6FF 19% 32%,
        #E53935 33% 45%,
        #EAF6FF 46% 60%,
        #172A45 61% 100%
    );

    border: 12px solid #65CFFF;
    box-shadow: 0 0 45px #168AC5;
}

/* Realistic flying dart */
.dart {
    position: fixed;
    width: 125px;
    height: 14px;
    left: 80%;
    top: 78%;
    z-index: 0;
    pointer-events: none;
    transform: rotate(45deg);
    transform-origin: 0 50%;
    animation: dartMove 2.5s ease-in-out infinite;
}
/* Metallic dart barrel */
.dart-body {
    position: absolute;
    width: 75px;
    height: 10px;
    left: 25px;
    top: 2px;
    border-radius: 5px;
    background: linear-gradient(
        to bottom,
        #FFFFFF,
        #8296A8,
        #EAF6FF,
        #536779
    );
    box-shadow: 0 0 8px #7DDCFF;
}

/* Pointed metal tip */
.dart-tip {
    position: absolute;
    left: 0;
    top: 4px;
    width: 0;
    height: 0;
    border-right: 28px solid #DCEBFA;
    border-top: 3px solid transparent;
    border-bottom: 3px solid transparent;
}

/* Dart flights */
.dart-flight {
    position: absolute;
    right: 0;
    top: -5px;
    width: 28px;
    height: 24px;
    background: linear-gradient(135deg, #168AC5, #FFB52E);
    clip-path: polygon(0 50%, 100% 0, 85% 50%, 100% 100%);
}

@keyframes dartMove {
    0% {
        left: 80%;
        top: 78%;
        opacity: 0;
    }

    15% {
        opacity: 1;
    }

    70%, 100% {
        left: 50%;
        top: 52%;
        opacity: 1;
    }
}
@keyframes boardShake {
    0%, 69% {
        transform: translate(-50%, -50%);
    }

    70% {
        transform: translate(-50%, -50%);
    }

    71% {
        transform: translate(-50%, -50%) translateX(-7px);
    }

    73% {
        transform: translate(-50%, -50%) translateX(7px);
    }

    75% {
        transform: translate(-50%, -50%) translateX(-5px);
    }

    77% {
        transform: translate(-50%, -50%) translateX(5px);
    }

    80%, 100% {
        transform: translate(-50%, -50%);
    }
}
/* Keep tabs above the dart */
.stTabs {
    position: relative;
    z-index: 2;
}

/* Keep interview content readable */
.stMainBlockContainer {
    position: relative;
    z-index: 1;
}

/* Keep content above background */
.stMainBlockContainer {
    position: relative;
    z-index: 1;
}

h1, h2, h3, p, label {
    color: #EAF6FF;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    color: #ADE8F4;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #55CCFF !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #168AC5, #35B8E8);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
}

.stButton > button:hover {
    box-shadow: 0 0 15px #35B8E8;
    transform: scale(1.03);
}
header[data-testid="stHeader"] {
    background-color: #176B91 !important;
}

[data-testid="stToolbar"] {
    background-color: #176B91 !important;
}
background: linear-gradient(
    135deg,
    #176B91,
    #263746
);
</style>
""", unsafe_allow_html=True)
st.markdown("""
<div class="dart">
    <div class="dart-tip"></div>
    <div class="dart-body"></div>
    <div class="dart-flight"></div>
</div>
""", unsafe_allow_html=True)

st.title("🎯 AI Interview Performance Analyzer")

st.markdown( "### Practice. Analyze. Improve.")

st.write( "Practice technical interview questions and receive "
                "instant feedback on your answers.")
st.divider()

 # Sidebar design
with st.sidebar:
    st.markdown("""<style>[data-testid="stSidebar"] {
    background-color: #B8D6B2;}[data-testid="stSidebar"] *
    {
    color: white;
    } 
    </style>""", unsafe_allow_html=True)
    
    st.title("🎯 Interview Analyzer")

    st.write("Welcome to your interview practice space!")

    st.divider()

    st.subheader("📌 How to use")

    st.write("1. Select an interview question.")
    st.write("2. Write your answer.")
    st.write("3. Click Analyze Answer.")
    st.write("4. Review your performance.")

    st.divider()

    st.caption("Built with Python, Pandas and Streamlit, NLP, TF-IDF, Machine Learning.")

# Load interview questions
df = pd.read_csv("data/interview_questions.csv")

practice_tab, ranking_tab = st.tabs([
    "🎤 Interview Practice",
    "🏆 Round Rankings"
])
with practice_tab:

    # Practice heading and Restart button
    col1, col2 = st.columns([5, 1])

    with col1:
        st.subheader(
            f" Interview Practice — Round "
            f"{st.session_state.current_round}/3"
        )

    with col2:
        st.button(
            "🔄 Restart",
            on_click=restart_app,
            disabled=(
                len(st.session_state.round_answers) != len(df)
                or st.session_state.current_round == 3
            ),
            use_container_width=True
        )

# Question selection
    remaining_questions = [
        q for q in df["question"]
        if q not in st.session_state.round_answers
    ]
if remaining_questions:
    question = st.selectbox(
    "Choose an interview question:",
    [""] + remaining_questions,
    format_func=lambda x: "Select a question to begin..." if x == "" else x,
    key=f"selected_question_{st.session_state.current_round}",
    on_change=clear_answer
)
else:
    question = None
    st.success("🎉 All 10 questions have been attempted!")
    
# Pause dart and board when a question is selected
if question != "" and question is not None:
    st.markdown("""
    <style>
    .dart,
    .stApp::before {
        animation-play-state: paused !important;
    }
    </style>
    """, unsafe_allow_html=True)

else:
    st.markdown("""
    <style>
    .dart,
    .stApp::before {
        animation-play-state: running !important;
    }
    </style>
    """, unsafe_allow_html=True) 
    
# Answer container
if question is not None and question !="":

        # Answer container
        with st.container(border=True):

            st.subheader("🎤 Your Answer")

            audio_value = st.audio_input(
                "🎙️ Speak your answer",
                key=f"audio_recording_{question}_{st.session_state.audio_reset}"
            )

            if audio_value is not None:

                if st.button("Convert Voice to Text"):

                    recognizer = sr.Recognizer()

                    try:
                        audio_bytes = audio_value.getvalue()

                        with sr.AudioFile(
                            io.BytesIO(audio_bytes)
                        ) as source:

                            audio_data = recognizer.record(source)

                        transcript = recognizer.recognize_google(
                            audio_data
                        )

                        st.session_state.answer_text = transcript

                        st.success("Voice converted successfully!")

                    except sr.UnknownValueError:
                        st.warning(
                            "Couldn't understand the recording."
                        )

                    except sr.RequestError:
                        st.error(
                            "Speech recognition service unavailable."
                        )

            answer = st.text_area(
                "Type or edit your answer",
                key="answer_text",
                height=200,
                placeholder="Type here or record your answer above...")

        
   
    
# Get expected keywords
        expected_keywords = df.loc[
            df["question"] == question,
            "expected_keywords"
        ].iloc[0]

        expected_answer = df.loc[
            df["question"] == question,
            "expected_answer"
        ].iloc[0]

        # Analyze Answer
        if st.button("Analyze Answer"):

            if answer.strip():

                result = analyze_full_answer(
                    answer,
                    expected_keywords,
                    expected_answer
                )
                st.session_state.analysis_result = result

                # Save round score
                st.session_state.round_answers[question] = (
                    result["final_score"]
                )

                # Save answer history
                st.session_state.answer_history.append({
                    "Question": question,
                    "Your Answer": answer,
                    "Overall Score": result["final_score"]
                })

                # Display results
                st.subheader("Your Results")

                score = result["final_score"]

                st.metric("Overall Score", f"{score:.2f}%")

                # Complete round after all questions
                if len(st.session_state.round_answers) == len(df):

                    round_average = (
                        sum(st.session_state.round_answers.values())
                        / len(df)
                    )

                    if not any(
                        r["Round"] == st.session_state.current_round
                        for r in st.session_state.round_scores
                    ):

                        st.session_state.round_scores.append({
                            "Round": st.session_state.current_round,
                            "Average Score": round(round_average, 2)
                        })

                    st.success(
                        f"🎉 Round {st.session_state.current_round} "
                        f"completed! Average Score: "
                        f"{round_average:.2f}%"
                    )

            else:
                st.warning("Please enter your answer first.")

            
# Overall score progress
            score = result["final_score"]

            st.progress(
                    score / 100,
                    text=f"Your Overall Score: {score}%"
                )

                # Score feedback
            if score >= 80:
                st.success("Excellent! Great answer.")

            elif score >= 50:
                st.warning(
                    "Good attempt! You can improve further."
                )

            else:
                st.error(
                    "Keep practicing! Add more relevant concepts."
                )
                result = st.session_state.analysis_result
                

        # NLP feedback
            col_left, col_center, col_right = st.columns([1, 2, 1])

            with col_center:
                st.subheader("NLP Analysis")

                similarity = result["similarity_score"]

                if similarity >= 75:
                    st.success(
                        "Your answer has strong wording overlap "
                        "with the expected answer."
                    )

                elif similarity >= 40:
                    st.info(
                        "Your answer has some wording overlap. "
                        "Try including more relevant concepts."
                    )

                else:
                    st.warning(
                        "Your answer has low wording overlap. "
                        "Try explaining the key concepts more clearly."
                    )

  # Display score metrics
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.markdown("**Keyword Coverage**")
                st.metric(label=" ", value=f"{result['keyword_score']}%")

            with col2:
                st.markdown("**TF-IDF Similarity**")
                st.metric(label=" ", value=f"{result['similarity_score']}%")

            with col3:
                st.markdown("**Semantic Similarity**")
                st.metric(label=" ", value=f"{result['semantic_score']}%")

            with col4:
                st.markdown("**Overall Score**")
                st.metric(label=" ", value=f"{result['final_score']}%")
                
            # Reference answer
        with st.expander("View Expected Answer"):
             st.write(expected_answer)


        if result is not None:

    # Keyword Analysis
            st.subheader("Keyword Analysis")

            found_col, missing_col = st.columns(2)

            with found_col:
                st.markdown("#### ✅ Keywords Found")

                if result["found_keywords"]:
                    st.success(", ".join(result["found_keywords"]))
                else:
                    st.info("No expected keywords found.")

            with missing_col:
                st.markdown("#### 📌 Keywords to Improve")

                if result["missing_keywords"]:
                    st.info(
                "Suggestions: Try including these concepts: "
                + ", ".join(result["missing_keywords"])
            )
                else:
                    st.success("You covered all the expected keywords!")
st.markdown("""<style>
/* Score card */
[data-testid="stMetric"] {
    background-color: #EAF4FF;
    border: 1px solid #9CCBEE;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #183B56;
}

[data-testid="stMetricLabel"] {
    color: #172A45 !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

[data-testid="stMetricValue"] {
    color: #168AC5 !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}
}
.stButton > button {
    background-color: #6EA89E;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 24px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #6EA89E;
    color: white;
}
    div[data-baseweb="select"] > div {
    background-color: #A6D2C8;
    color: white;
    border: 1px solid #9CCBEE;
}

.stTextArea textarea {
    background-color: #A6D2C8;
    color: white;
    border: 1px solid #9CCBEE;
}

.stTextArea textarea::placeholder {
    color: white;
}

/* Keyword feedback boxes */
[data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid #C5C6C7;
    padding: 12px;
}

/* Section headings */
h3 {
    color: #C5C6C7;
}
</style>""", unsafe_allow_html=True)
# Answer History Button

button_label = (
    "📊 Hide Full Answer History"
    if st.session_state.show_history
    else "📊 View Full Answer History"
)

if st.button(button_label):
    st.session_state.show_history = not st.session_state.show_history


# Display Answer History

if st.session_state.show_history:

    st.divider()
    st.subheader("📊 Your Answer History")

    if st.session_state.answer_history:

        history_df = pd.DataFrame(st.session_state.answer_history)

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        # Performance Trend
        st.subheader("📈 Performance Trend")

        scores = pd.to_numeric(
            history_df["Overall Score"].astype(str).str.replace("%", "", regex=False),
            errors="coerce"
        )

        if scores.notna().any():

            fig, ax = plt.subplots(figsize=(9, 4))

            attempts = list(range(1, len(scores) + 1))

            ax.set_facecolor((0.04, 0.12, 0.23, 0.45))
            fig.patch.set_facecolor((0.04, 0.12, 0.23, 0.0))

            ax.patch.set_alpha(0.45)
            fig.patch.set_alpha(0.0)
            ax.plot(
                attempts,
                scores,
                color="#54C8FF",
                linewidth=3,
                marker="o",
                markersize=8,
                markerfacecolor="#FFFFFF",
                markeredgecolor="#54C8FF",
                markeredgewidth=2
            )

            ax.fill_between(
                attempts,
                scores,
                color="#54C8FF",
                alpha=0.15
            )

            ax.set_title(
                "Your Performance Journey",
                color="white",
                fontsize=16,
                fontweight="bold",
                pad=20
            )

            ax.set_xlabel("Attempt", color="white")
            ax.set_ylabel("Overall Score (%)", color="white")

            ax.tick_params(colors="white")

            ax.set_ylim(
                min(-10, scores.min() - 5),
                max(100, scores.max() + 5)
            )

            ax.grid(
                True,
                linestyle="--",
                alpha=0.15
            )

            for spine in ax.spines.values():
                spine.set_visible(False)

            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        else:
            st.info("No performance data available yet.")

        # Performance Summary
        st.subheader("🏆 Performance Summary")

        total_attempts = len(history_df)

        average_score = scores.mean()
        highest_score = scores.max()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("### Total Attempts")
            st.metric(
                label=" ",
                value=total_attempts
            )

        with col2:
            st.markdown("### Average Score")
            st.metric(
                label=" ",
                value=f"{average_score:.2f}%" if pd.notna(average_score) else "N/A"
            )

        with col3:
            st.markdown("### Highest Score")
            st.metric(
                label=" ",
                value=f"{highest_score:.2f}%" if pd.notna(highest_score) else "N/A"
            )
               

# Round Rankings
with ranking_tab:

    st.divider()
    st.subheader("🏆 Round Rankings")

    if st.session_state.round_scores:

        rankings_df = pd.DataFrame(
            st.session_state.round_scores
        )

        rankings_df = rankings_df.sort_values(
            by="Average Score",
            ascending=False
        ).reset_index(drop=True)

        rankings_df.insert(
            0,
            "Rank",
            range(1, len(rankings_df) + 1)
        )
        # Round rankings displayed from highest to lowest score
        round_tabs = st.tabs([
                f"🏆 Rank {int(row['Rank'])} - Round {int(row['Round'])}"
                for _, row in rankings_df.iterrows()
            ])

        for (_, row), tab in zip(
                rankings_df.iterrows(), round_tabs
            ):
          with tab:
                    round_num = int(row["Round"])
                    avg = row["Average Score"]
                    rank = int(row["Rank"])

                    st.subheader(f"Round {round_num}")

                    st.metric(
                        label="Average Score",
                        value=f"{avg:.2f}%"
                    )

                    st.success(f"🏆 Rank #{rank}")
         
    else:
        st.info("Complete your first round to see rankings!")
