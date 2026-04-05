# 🚗 AutoValue Pro — AI-Powered Used Car Valuation

A full-stack web application that provides accurate used car valuations using AI vision analysis. Upload car photos, enter vehicle details, and get a comprehensive market value report instantly.

![AutoValue Pro](https://img.shields.io/badge/AutoValue-Pro-red?style=for-the-badge&logo=car&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0+-green?style=for-the-badge&logo=flask&logoColor=white)

---

## ✨ Features

- 📸 **Photo Analysis** — Upload up to 10 car photos for AI visual inspection
- 📋 **Detailed Form** — Enter year, make, model, mileage, condition, damages, rust, and more
- 💰 **Market Valuation** — Get a low/mid/high price range based on real market data
- ⭐ **Condition Score** — 1–10 score with grade (Excellent / Good / Fair / Poor / Salvage)
- 🔍 **Full Condition Report** — Tabbed report covering exterior, interior, mechanical, safety, rust, tires
- ✅ **Pros & Cons** — Auto-generated strengths and weaknesses
- 💡 **Recommendations** — What to fix before selling or buying
- 🤝 **Negotiation Tips** — AI-written advice for buyers and sellers
- 🛻 **Car Listings** — Browse 9 sample pre-valued used car ads with filters

---

## 🖥️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, Tailwind CSS, Vanilla JavaScript |
| Backend | Python, Flask |
| AI Engine | Anthropic API (Vision + Language) |
| Styling | Tailwind CSS CDN, Font Awesome |

---

## 📁 Project Structure

```
car-value-app/
├── frontend/
│   └── index.html          # Full UI (Tailwind CSS + Vanilla JS)
├── backend/
│   ├── app.py              # Flask server + AI valuation API
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Environment variable template
├── .gitignore
├── run.sh                  # Start script
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- An Anthropic API key ([get one here](https://console.anthropic.com))

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/MadhuNangunuri/Auto-Value.git
cd Auto-Value
```

**2. Install dependencies**
```bash
pip3 install flask flask-cors anthropic python-dotenv
```

**3. Set up your API key**
```bash
cp backend/.env.example backend/.env
```
Open `backend/.env` and replace with your actual key:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**4. Run the app**
```bash
bash run.sh
```

**5. Open in browser**
```
http://127.0.0.1:5001
```

---

## 📸 How to Use

1. **Upload Photos** — Drag & drop car images (exterior, interior, engine bay, damage areas)
2. **Fill in Details** — Year, make, model, mileage, condition, damages, rust level, etc.
3. **Click Analyze** — AI inspects everything and calculates market value
4. **Get Your Report** — View price range, condition score, pros/cons, and recommendations

---

## 🔧 Valuation Factors

The AI considers all of the following:

| Category | Details |
|---|---|
| **Basic Info** | Year, make, model, trim, mileage, owners |
| **Specifications** | Transmission, drivetrain, engine, fuel type |
| **Condition** | Overall grade, service history, accident history |
| **Damage** | Body, mechanical, interior damage levels |
| **Rust** | None / Light / Moderate / Severe |
| **Mechanical** | Wheel alignment, tires, brakes, engine, A/C, electronics |
| **Photos** | Visual AI inspection of uploaded images |

---

## ⚠️ Disclaimer

Valuations are estimates based on provided information and AI analysis. Always consult a certified mechanic and check official vehicle history reports before making a purchase decision.

---

## 📄 License

MIT License — free to use and modify.
