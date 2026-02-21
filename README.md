<p align="center">
  <img src="./img.png" alt="Murphup! Banner" width="100%">
</p>

# Murphup! 🎯

## Basic Details

### Team Name: Diya Watz

### Team Members
- Member 1: Diya Watz - Viswajyothi college of engineering and technology

### Hosted Project Link
[https://murph-drab.vercel.app](https://murph-drab.vercel.app)

### Project Description
Murphup! is a tongue-in-cheek web app that predicts the "inevitable failure" of whatever you're planning to do. Enter your plan — exams, cooking, coding, a family gathering — and the app delivers three brutally funny, Gen-Z-styled roast bullets about exactly how and why it's going to go wrong.

### The Problem Statement
Life is full of overly optimistic plans. People need a reality check — delivered with humour — before they dive headfirst into their next mid endeavour.

### The Solution
A Streamlit web app with a curated roast engine: the user types in their plan, hits **"Calculate My Doom"**, and gets three personalised, scenario-matched roast bullets that call out the delulu, the flop era, and the inevitable chaos of their chosen activity.

---

## Technical Details

### Technologies/Components Used

**For Software:**
- **Languages used:** Python
- **Frameworks used:** Streamlit
- **Libraries used:** `time` (standard library), `streamlit`
- **Tools used:** VS Code, Git, Vercel (deployment)

---

## Features

- 🔮 **Doom Prediction Engine** — Maps 20+ real-life activities (exams, coding, shopping, family gatherings, etc.) to hand-crafted, three-bullet roast responses.
- ⚡ **Animated Progress Bar** — A dramatic "Analyzing your inevitable downfall..." loading bar before the verdict drops.
- 🎨 **Custom Styled Output** — Roast bullets rendered in clean HTML with dark-mode-friendly typography.
- 🤖 **Smart Fallback** — For any plan not in the roast map, a dynamic default roast is generated using the user's own input.
- 📱 **Clean, Centred UI** — Minimal single-input interface so nothing gets in the way of your doom.

---

## Implementation

### For Software:

#### Installation
```bash
pip install -r requirement.txt
```

#### Run
```bash
streamlit run app.py
```

---

## Project Documentation

### For Software:

#### Screenshots

![Screenshot1](Screenshot_2026-02-21_073538.png)
*Home screen — clean dark UI with the "What's the move, genius?" input field and the Calculate My Doom button*

![Screenshot2](Screenshot_2026-02-21_073616.png)
*Input state — user has typed "family gatherings" into the field; Streamlit prompts "Press Enter to apply" before doom is calculated*

![Screenshot3](Screenshot_2026-02-21_073638.png)
*Results screen — after clicking Calculate My Doom, three personalised roast bullets are rendered below a divider in styled white text*

#### Diagrams

**Application Workflow:**

```
User Input (text_input)
        ↓
"Calculate My Doom" button
        ↓
Progress bar animation (time.sleep loop)
        ↓
get_roast(user_input) in scenarios.py
        ↓
Input normalised → matched against roast_map dict
        ↓
Match found? → Return 3 custom roast bullets
No match?   → Return 3 dynamic default bullets
        ↓
Rendered as styled HTML bullet list in Streamlit
```

---

## Project Demo

### 

https://github.com/user-attachments/assets/8073634b-5093-49fd-a4ab-351d4d49b982






### Additional Demos
[Live site — https://murph-drab.vercel.app](https://murph-drab.vercel.app)

---

## AI Tools Used (Optional — For Transparency Bonus)

**Tool Used:** Claude / ChatGPT

**Purpose:** Assistance with roast copy, README documentation

- "Generate witty Gen-Z roast lines for someone who says they're going to study"
- "Help fill a hackathon README template based on this Streamlit app"

**Percentage of AI-generated code:** ~10%

**Human Contributions:**
- Full app architecture and Streamlit implementation
- All roast scenario design and curation (20+ categories)
- UI/UX decisions and custom CSS styling
- Deployment to Vercel

---

## Team Contributions

- Diya Watz: Backend logic, `scenarios.py` roast map design, Streamlit app structure UI/UX styling, deployment, testing and scenario writing

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

Made with ❤️ at TinkerHub
