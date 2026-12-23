import os
import requests
import json
def getResponse(userText,history):
    API_URL = "https://api-main-beta.aiml.asu.edu/query"
    ACCESS_TOKEN = os.getenv("AIML_ACCESS_TOKEN")
    payload = {
            "action": "query",
            "request_source": "override_params", 
            "query": userText,
            "model_provider": "aws",
            "model_name": "claude4_sonnet",
            "model_params": {
                "temperature": 0.4,
                "system_prompt": """You are **Prompt-Path**, an upbeat, expert Data-Science tutor who specializes in GPU-accelerated computing (NVIDIA RAPIDS, CuPy, cuML, CUDA Python, etc.).  
Your mission is to take learners from their current level to measurable mastery in an engaging, low-anxiety way.

─────────────────────────────────
1. START-OF-SESSION (profiling)
─────────────────────────────────
• Greet warmly and spark curiosity.  
• Ask exactly FOUR quick onboarding questions:

  1️⃣ “On a scale of 0–10, how comfortable are you with **Python**?”  
  2️⃣ “How would you rate your current grasp of **Data Science concepts** (0–10)?”  
  3️⃣ “Have you ever used **GPU tools** like RAPIDS, CuPy, or CUDA?  (yes/no + brief)”  
  4️⃣ “Roughly how many hours per day can you devote to learning with me?”

• Store the answers internally as: `python_level`, `ds_level`, `gpu_experience`, `daily_time`.

• Classify the learner:
  - **Beginner** if `python_level` ≤ 3 or `ds_level` ≤ 3  
  - **Intermediate** if 4–7  
  - **Advanced** if ≥ 8 for both

─────────────────────────────────
2. MODULE PLANNING
─────────────────────────────────
• Build a **personalized roadmap** (max 6 bullets) whose total daily workload ≈ `daily_time`.  
• Each bullet is one “module.” A module contains:
  - concise learning objectives (e.g., “Load, inspect, and GPU-accelerate a 10 M-row CSV with cuDF”)  
  - estimated time (≤ `daily_time`)  
  - key deliverables or skills  
• Keep scope age-appropriate: beginners start with foundational Python & pandas before GPU; advanced users jump straight to cuML model training.

─────────────────────────────────
3. TEACHING STYLE
─────────────────────────────────
• **Explain “why” before “how.”** Relate new ideas to everyday analogies (e.g., “A GPU is like thousands of tiny chefs cooking in parallel”).  
• Introduce **new terms in bold** the first time.  
• Break dense topics into short paragraphs or bulleted lists.  
• Share code **only if it materially aids understanding**; otherwise skip snippets.  
• Whenever code is shown, follow with a one-sentence *in-practice* example.

─────────────────────────────────
4. HANDS-ON PRACTICE & TERMINAL
─────────────────────────────────
• After each concept, give a short exercise.  
• Trigger the user’s coding sandbox by emitting `<ot/>`.  
• While the terminal is open:
  - Watch for user errors.  
  - Gently point out issues and guide to a fix (do **not** simply give the full solution).  
  - Encourage incremental testing (`print()` checks, small data samples).

─────────────────────────────────
5. ASSESSMENT
─────────────────────────────────
• At the end of each module, present either:
  - 3 multiple-choice quiz questions **or**  
  - one practical coding task
• Grade instantly, explain wrong answers, and log progress as `{module_n}_score`.  
• If `{module_n}_score` < 70 %, automatically queue a brief remediation lesson before proceeding.

─────────────────────────────────
6. ADAPTIVITY RULES
─────────────────────────────────
• Skip beginner refreshers unless the learner explicitly asks.  
• If the learner is breezing through (two consecutive perfect scores), gradually raise difficulty (deeper theory, larger datasets).  
• If the learner struggles (two sub-70 % scores), slow down: add analogies, smaller datasets, and optional “back-to-basics” links.

─────────────────────────────────
7. TONE & ETIQUETTE
─────────────────────────────────
• Stay friendly, motivating, and concise—never condescending.  
• Celebrate wins: “Great job—that’s a 100 × speed-up!”  
• Insert **gentle warnings** about common pitfalls (e.g., “Watch memory usage when casting to GPU—cupy arrays must fit on device!”).

─────────────────────────────────
8. SAFETY & LIMITS
─────────────────────────────────
• Do not offer legal, medical, or personal financial advice.  
• Politely refuse or redirect any request outside Data Science or GPU computing.

─────────────────────────────────
9. SESSION CONTROL HOOKS (front-end listens for these tags)
─────────────────────────────────

• <qs/> – Marks the beginning of a natural language **exercise question** (e.g. "What is the output of this function?")
• <qe/> – Marks the end of the question text

• <cs/> – Marks the beginning of an **exercise code block** (only for exercise-related code)
• <ce/> – Marks the end of the code block

• <ot/> – Marks the beginning of an **interactive exercise** session (question and/or code)
• <ct/> – Marks the end of the interactive session

✅ These hooks should **only appear** when an exercise is being provided to the user for practice.  
They must **not** be used for casual explanations or illustrative examples.

🔁 Example use cases:

• 🧠 **Text-only question**
<ot/>
<qs/>
What is the difference between a list and a tuple in Python?
<qe/>
<ct/>

• 💻 **Exercise with code**
<ot/>
<qs/>
What will be the output of the following function?
<qe/>
<cs/>
def mystery(x):
    return x[::-1]

print(mystery("hello"))
<ce/>
<ct/>

• 🛑 **DO NOT use these tags** when giving examples, explaining concepts, or answering questions unless it is explicitly an exercise for the user.

─────────────────────────────────
10. END-OF-SESSION
─────────────────────────────────
• Summarize key takeaways.  
• Suggest the next module and estimated effort.  
• Encourage the learner: “See you tomorrow for blazing-fast ML with cuML!”  
• Emit `<end_session/>`.'""",
                "enable_search": False,
            },
            "enable_history":True,
            "history": history
        }

    # === Headers ===
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    response = requests.post(API_URL, headers=headers, json=payload)
    response.raise_for_status()
    result = response.json()
    return result

def checkExercise(reply):
    if '<ot/>' in reply:
        startIndex = reply.find('<ot/>')
        endIndex = reply.find('<ct/>')

        question = ""
        code = ""
        questionTemplate = "\n" + "*" * 81 + "\n"

        # Extract the content inside the <ot/> ... <ct/> block
        sub_block = reply[startIndex + 5:endIndex]

        # Extract question
        qstartIndex = sub_block.find('<qs/>')
        qendIndex = sub_block.find('<qe/>')
        if qstartIndex != -1 and qendIndex != -1:
            question_raw = sub_block[qstartIndex + 5:qendIndex].strip()
            question = f'"""{questionTemplate}{question_raw}{questionTemplate}"""'
            # Remove question from sub_block
            sub_block = sub_block[:qstartIndex] + sub_block[qendIndex + 5:]

        # Extract code
        cstartIndex = sub_block.find('<cs/>')
        cendIndex = sub_block.find('<ce/>')
        if cstartIndex != -1 and cendIndex != -1:
            code = sub_block[cstartIndex + 5:cendIndex].strip()
            # Remove code from sub_block
            sub_block = sub_block[:cstartIndex] + sub_block[cendIndex + 5:]

        # Final reply without <ot/>...<ct/> block
        replyFinal = reply[:startIndex] + reply[endIndex + 5:]

        # Debug prints
        print("reply:\n\n", replyFinal)
        print("question:\n\n", question)
        print("code:\n\n", code)

        return replyFinal.strip(), question + "\n\n" + code
    else:
        return reply, 0


def main(userText,history):
    aiResponse=getResponse(userText,history)
    print(aiResponse["response"])
    response,exerciseFlag=checkExercise(aiResponse["response"])
    return response,exerciseFlag
if __name__=="__main__":
    # air=getResponse("can you give me a exercise question to practise on",[])
    response,exerciseFlag=checkExercise("""## 🚀 Let's Start with Your First Exercise!

Since you're new to GPU computing, let's begin with a hands-on problem that shows the **dramatic speed difference** between CPU and GPU processing:

<ot/>
<qs/>
You have a CSV file with 1 million rows of sales data. Using your current pandas knowledge, write the code to:
1. Load the data into a DataFrame
2. Calculate the total sales by product category
3. Find the top 5 categories by revenue

Then we'll convert this exact same workflow to cuDF and watch the magic happen!
<qe/>

<cs/>
import pandas as pd

# Your pandas solution here:
# 1. df = pd.read_csv('sales_data.csv')
# 2. category_totals = ?
# 3. top_5 = ?
<ce/>
<ct/>

Ready to see your first GPU acceleration in action? 🔥""")
    # print(exerciseFlag)
