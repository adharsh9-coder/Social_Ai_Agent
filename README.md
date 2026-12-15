---
title: Social Ai Agent
emoji: 👁
colorFrom: yellow
colorTo: yellow
sdk: docker
pinned: false
license: mit
---

# Vibe-Adaptive Social Media Engagement Simulator API

Final Year Project component – **Vibe-Adaptive Advertisement Optimizer Using Reinforcement Learning**.

This Space exposes an API that simulates **human-like social media engagement** on cosmetics ad images.  
It generates realistic **likes, reactions, CTR, and comments** that mimic data returned by platforms like Instagram/Facebook Graph API and is used to train and test our RL feedback loop.

---

## 🔍 What This API Does

Given a **product ad image** (e.g., skincare serum banner), the API:

1. Analyzes the image using a **vision-language model** (Meta Llama 4 Scout on Groq).[file:63][web:30]
2. Simulates multiple **user personas** (Gen Z influencer, skeptical mom, luxury buyer, etc.) scrolling a social feed.[file:63]
3. For each persona, generates:
   - A **reaction** (love/like/wow/haha/neutral/angry)
   - A short, authentic **Instagram-style comment** (or skips commenting)
   - A **click / no-click** decision
4. Aggregates everything into campaign-level metrics:
   - `total_no_of_likes`
   - `total_no_of_ctr` (click-through rate)
   - `reactions` distribution
   - `comments` (array of plain comment texts)

This synthetic engagement data is then used in our main project to compute **sentiment scores and RL rewards** for optimizing future ad creatives.[file:1]

---

## 🧠 Tech Stack

- **FastAPI** – REST API framework
- **Groq API** – Llama 4 Scout (vision) + Llama 4 Maverick (text)[web:30]
- **Python 3.10+**
- **Hugging Face Spaces** – Docker-based deployment

---

## 📦 API Endpoints

### `POST /simulate`

Simulate engagement for a single ad image.

**Request (multipart/form-data)**

- `image`: file upload (jpg/png/webp)

Example with `curl`:

```bash
curl -X POST "https://<your-space>.hf.space/simulate" \
  -F "image=@serum_ad.png"
```

**Response (JSON)**

```json
{
  "total_no_of_likes": 245,
  "total_no_of_ctr": 2.34,
  "reactions": {
    "love": 67,
    "like": 120,
    "wow": 8,
    "haha": 3,
    "sorry": 0,
    "angry": 1
  },
  "comments": [
    "obsessed with the glow omg ✨💦 #skincare",
    "pricey but looks luxe ngl 😅",
    "need this in my night routine asap!",
    "hmm ingredients look good, collagen + peptides 🔬"
  ]
}
```

Field mapping:

- `total_no_of_likes` → total likes across simulated users  
- `total_no_of_ctr` → CTR in percent for this simulated campaign  
- `reactions` → counts per standard Graph API reaction type  
- `comments` → array of **only comment texts** (ideal for sentiment analysis input)

### `GET /health`

Simple health check.

```json
{ "status": "running", "model": "llama-4-scout" }
```

---

## 👥 Personas

The simulator uses 15 cosmetics-relevant personas such as:

- `GenZ_Influencer` – trendy, emoji-heavy, high engagement bias  
- `Skeptical_Mom` – practical, questions efficacy  
- `Luxury_Buyer` – packaging and premium brand focused  
- `StudentBudgeter` – under-₹500 hacks, affordability  
- `CleanBeautyAdvocate` – vegan, cruelty‑free, ingredient-conscious  

Each persona has an `engagement_bias` which influences how often they like, comment, and click.

---

## ⚙️ Internal Logic (High-Level)

1. **Image Ingestion**  
   - API receives an uploaded file  
   - Image converted to base64 and passed to the vision model

2. **Ad Understanding**  
   - Llama 4 Scout describes product, colors, vibe, target audience, and hooks.[file:63]

3. **User Simulation**  
   - Random sample of personas (e.g., 50–100)  
   - Each persona calls Llama 4 Maverick with a prompt that forces:
     - Realistic Instagram-style reaction
     - Short, varied comment (or none)
     - Click decision

4. **Aggregation**  
   - Reactions → reaction histogram + total likes  
   - Clicks → CTR from impressions (default 5,000, or configurable)  
   - Comments → simple list of comment texts

---

## 🔐 Environment / Secrets

This Space requires a **Groq API key**:

- Set `GROQ_API_KEY` in the **HF Space Secrets** tab (Settings → Variables & secrets).[web:30]

No keys are hardcoded in the repo.

---

## 🧩 Integration in FYP

In the main FYP backend:

- Call this `/simulate` API with each generated ad image.
- Store:
  - `total_no_of_likes` (int4)
  - `total_no_of_ctr` (float8)
  - `reactions` (jsonb)
  - `comments` (jsonb – array of strings)
- Run sentiment analysis on `comments` (e.g., RoBERTa) and combine with likes/CTR to compute **RL rewards**.[file:1]

---

## 🚀 Local Development

```bash
pip install -r requirements.txt
export GROQ_API_KEY=your_key_here
uvicorn app:app --reload --host 0.0.0.0 --port 7860
```

Open `http://localhost:7860/docs` for interactive Swagger UI.

---

## 📄 License

This project is released under the **MIT License** – see `LICENSE` file for details.
