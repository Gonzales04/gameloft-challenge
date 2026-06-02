# Gameloft QA Automation & AI Challenge - play.ludigames.com

This repository contains the automated test suite built for the Gameloft Builders Lab Internship Challenge. It targets customized user-experience bottlenecks such as search interaction issues, input latency mitigation, and dynamic full-screen ad detection.

## 🚀 Automated Scenarios

1. **API - Homepage Latency:** Measures the precise server response time to monitor potential structural input-lag issues on the portal.
2. **API - Search Integrity:** Validates that the backend search query handlers operate successfully under standard payloads.
3. **UI - Search Handler (Enter Key):** Automates typing within the search input and mimics an `Enter` press to detect missing event-listeners.
4. **UI - Ad Overlay Detector:** Accesses interactive tiles to monitor structural advertisement wrappers that pop up during active user flows.
5. **UI - Hover Preview State:** Investigates the home screen cards to evaluate missing active micro-gameplay trailers on hover.

## 🛠️ Installation & Execution Instructions

Ensure you have **Python 3.8+** installed on your system.

1. **Clone the repository:**
```bash
git clone <your-github-repo-link>
cd gameloft-challenge
```

2. **Install core dependencies:**
```bash
python -m pip install pytest requests playwright
```

3. **Install Playwright system browsers:**     
```bash
python -m playwright install 
```

4. **Run the complete suite with verbose logging:**
```bash
python -m pytest test_ludigames.py -v
```

## 📊 Test Results Verification

![Test Results Passed](screenshot.png)