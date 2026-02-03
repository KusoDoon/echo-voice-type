# 🎤 ECHO Voice Type

**Push-to-talk speech-to-text that actually works.**

Press F8, speak, release → text appears instantly in any application.

---

## ✨ Features

- ⚡ **Instant transcription** (< 1 second with Groq)
- ⌨️ **Global hotkey** (F8 - customizable)
- 💰 **Dirt cheap** ($0.04/hour = ~$1/month for heavy usage)
- 🔒 **100% local** (audio never stored)
- 🌍 **Works everywhere** (any app, any text field)
- 🎯 **Smart validation** (ignores accidental clicks)
- 🆓 **Free & open source**

---

## 💰 Cost Comparison

| Service | Monthly Cost | Limits |
|---------|-------------|--------|
| **ECHO** | ~$1-2/month* | Unlimited |
| Otter.ai Pro | $16.99/month | 40 min/day max |
| Descript | $24/month | Limited hours |
| Rev.ai | $29/month | Pay per minute |

*Based on 5+ hours of daily usage with Groq's `whisper-large-v3-turbo`

**Real usage example:** 10 days of daily use = $0.20 total

---

## 🛠️ Tech Stack

- **Python 3.x** - Core language
- **Groq API** - Blazing fast Whisper inference
- **PyAudio** - Audio recording
- **Keyboard** - Global hotkey detection
- **PyInstaller** - Standalone executable

---

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/kusodoon/echo-voice-type
cd echo-voice-type
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get your Groq API key (FREE)
1. Sign up at [console.groq.com](https://console.groq.com)
2. Create an API key (free tier: 14,400 requests/day)
3. Copy your key

### 4. Configure
```bash
# Create .env file
echo "GROQ_API_KEY=your_key_here" > .env
```

### 5. Run
```bash
python main.py
```

---

## 📖 Usage

1. **Hold F8** while speaking (minimum 0.5 seconds)
2. **Release F8** when done
3. **Text appears** in your active application

**Tips:**
- Speak clearly and at normal pace
- Works in: emails, documents, code editors, chat apps, anywhere
- System tray icon for easy access

---

## 💡 Use Cases

✍️ **Writing 3x faster**
- Emails, documents, scripts

📝 **Meeting notes**
- Real-time transcription without switching apps

💬 **Messaging**
- Quick voice-to-text in Slack, Discord, etc.

🎬 **Content creation**
- Script writing, video descriptions

📚 **Journaling**
- Daily notes without typing fatigue

---

## 🔧 Customization

### Change hotkey
Edit `TRIGGER_KEY` in `main.py`:
```python
TRIGGER_KEY = 'f9'  # or any key you prefer
```

### Adjust minimum recording time
```python
MIN_RECORDING_DURATION = 1.0  # seconds
```

### Switch Whisper model
Edit `tools/transcriber.py`:
```python
model="whisper-large-v3"  # More accurate, $0.111/hr
# or
model="whisper-large-v3-turbo"  # 3x cheaper, $0.04/hr (default)
```

---

## 🏗️ Building Executable

Create standalone `.exe` (Windows):

```bash
# Run build script
build.bat

# Or manually:
pyinstaller main.spec
```

Executable will be in `dist/` folder.

---

## 🤝 Contributing

Pull requests welcome! 

**Ideas for contributions:**
- [ ] Auto-punctuation improvements
- [ ] Multi-language support
- [ ] Custom API endpoint (local Whisper)
- [ ] macOS/Linux support
- [ ] Settings GUI

---

## 📧 Contact

Built by **Brandon Descamps**

**Need custom AI automation for your business?**  
📩 DM me on [LinkedIn](https://www.linkedin.com/in/brandon-descamps-47195a335/)

**Check out my other projects:**  
🔗 [GitHub](https://github.com/KusoDoon)

---

## 📜 License

MIT License - do whatever you want with it!

---

⭐ **If this saved you hours of typing, star the repo!**
