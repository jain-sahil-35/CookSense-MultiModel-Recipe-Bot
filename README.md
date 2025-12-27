# 🍽️ Multi-Model Recipe Bot

A **Streamlit-based AI Recipe Generator** that intelligently detects whether a user’s prompt is recipe-related and, if so, generates a **structured, detailed recipe** using **LLMs from multiple providers**.

The application dynamically supports **Google Gemini** and **HuggingFace-hosted models**, ensuring flexibility, scalability, and clean structured outputs using **Pydantic + LangChain**.

---

## 🚀 Features

- 🔀 **Multi-Model Support**
  - Google Gemini (via `langchain-google-genai`)
  - HuggingFace Hub models (via `langchain-huggingface`)

- 🧠 **Automatic Input Classification**
  - Detects whether the user input is recipe-related before generation

- 🧾 **Structured Output**
  - Recipes generated in a strict schema using **Pydantic Output Parsers**
  - Ensures consistent fields like ingredients, steps, difficulty, and nutrition

- 🎨 **Interactive Streamlit UI**
  - Model selection from sidebar
  - Clean recipe cards
  - Expandable raw JSON view for developers

- 🔐 **Secure Configuration**
  - API keys managed via `.env`
  - `.gitignore` prevents accidental key leaks

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **LangChain**
- **Google Generative AI (Gemini)**
- **HuggingFace Hub**
- **Pydantic**
- **dotenv**

---

## 📂 Project Structure

MultiModel-Recipe-Bot/
│── app.py
│── requirements.txt
│── README.md
│── .gitignore
│── .env


---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/MultiModel-Recipe-Bot.git
cd MultiModel-Recipe-Bot
```

### 2️⃣ Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```
⚠️ The `.env` file is required locally but must NOT be committed to GitHub.

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 🔑 Environment Variables (Create a .env file)
```env
GOOGLE_API_KEY=your_google_api_key
HUGGINGFACEHUB_API_TOKEN=your_huggingface_api_token
```

### ▶️ Run the Application
```bash
streamlit run app.py
```

## 🧪 How It Works (High-Level)

- User enters a prompt
- LLM checks whether the input is recipe-related
- If YES:
    A structured recipe is generated using Pydantic schema
- If NO:
    User is informed the input is not recipe-related
- Output is displayed in a clean UI + optional raw JSON

## 📸 Demo
![UI Screenshot](screenshots/ui.png)

## 🎯 Use Cases

- AI-powered recipe generation
- Structured LLM output experimentation
- Multi-model LLM comparison
- Streamlit + LangChain portfolio project

## 🧠 Future Enhancements

- Recipe image generation
- Calorie & macro breakdown
- Multi-language support
- Save/share recipes
- Deployment on Streamlit Cloud / HuggingFace Spaces

## 👤 Author
Sahil Jain

## 📜 License
This project is open-source and available under the MIT License.