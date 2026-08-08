Ilorin Prep

A focused CBT preparation platform for students preparing for the University of Ilorin (UNILORIN) Post-UTME examination.

https://img.shields.io/badge/License-MIT-blue.svg
https://img.shields.io/badge/Made%20with-❤️-red.svg

---

📖 Overview

Ilorin Prep is a premium, lightweight Computer-Based Test (CBT) preparation platform designed specifically for UNILORIN Post-UTME aspirants. It provides realistic practice questions across English Language, Mathematics, and General Knowledge, helping students build confidence and readiness before exam day.

🎯 Purpose

Prepare smarter. Walk in ready.

The platform transforms traditional exam preparation into an interactive CBT experience, allowing students to:

· Practice with 100+ realistic UNILORIN-style questions
· Experience a timed CBT environment
· Track performance and identify weak areas
· Review mistakes with detailed explanations
· Build exam-day confidence

---

🚀 Features

Core Features

Feature Description
CBT Simulation Full-featured exam interface with timer, question navigation, and progress tracking
Question Bank 50 English questions, 50 Mathematics questions, 50 General Knowledge questions
Timed Exams 60-minute practice sessions mirroring the real UNILORIN Post-UTME
Instant Results Immediate scoring with subject-by-subject performance breakdown
Detailed Review Question-by-question review with correct answers and explanations
Dark/Light Mode Full theme support with persistent preference
Mobile Responsive Optimized for all devices - phone, tablet, and desktop

User Flow

```
Home → Guide → CBT → Results → Review → About
```

1. Home - Landing page introducing the platform
2. Guide - Pre-exam instructions and rules
3. CBT - The actual practice examination
4. Results - Performance summary and statistics
5. Review - Detailed question-by-question review with explanations
6. About - The story behind Ilorin Prep

---

🛠️ Tech Stack

Frontend

· HTML5 - Semantic markup
· CSS3 - Custom styling with dark/light theme
· Vanilla JavaScript - No frameworks, lightweight
· GSAP - Premium animations
· GSAP ScrollTrigger - Scroll-based animations
· Font Awesome - Iconography
· Google Fonts - Bricolage Grotesque + Inter

Data

· JSON - Question banks stored as JSON files
· localStorage - Exam progress and theme persistence

CDN Dependencies

```html
<!-- Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,700&family=Inter:opsz,wght@14..32,400;14..32,500;14..32,600;14..32,700&display=swap" rel="stylesheet">

<!-- Icons -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">

<!-- Animations -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
```

---

📁 Project Structure

```
ilorin-prep/
├── index.html          # Homepage
├── guide.html          # Pre-exam guide
├── exam.html           # CBT examination interface
├── result.html         # Results page
├── review.html         # Question review page
├── about.html          # About the platform
├── data/
│   ├── english.json    # 50 English questions
│   ├── mathematics.json # 50 Mathematics questions
│   └── general_knowledge.json # 50 General Knowledge questions
└── README.md           # This file
```

---

🎨 Design Philosophy

Aesthetic

· Minimal - Clean, uncluttered interface
· Premium - Polished, production-ready feel
· Academic but youthful - Professional yet approachable
· Lightweight - Fast loading, no unnecessary bloat

Colors

Role Color Hex
Primary Text Navy #0b1a2b
Background Off-white #fbfcfd
Accent Blue #2b6ed7
Borders Subtle Gray #eef3f9

Typography

· Headings: Bricolage Grotesque
· Body: Inter

---

📱 Responsive Breakpoints

Device Width Notes
Mobile Small 320px Full optimization
Mobile 375px - 414px Touch-optimized
Tablet 768px Adapted layouts
Desktop 1024px+ Full experience
Wide 1440px+ Max-width constraint

---

🧪 Question Bank Details

English Language (50 Questions)

Topic Count
Spelling 4
Grammatical Structure 7
Syntax 4
Concord 5
Comprehension & Interpretation 7
Synonyms & Antonyms 5
Phrasal Verbs 4
Prepositions 4
Question Tags 3
Grammatical Names & Functions 4
Oral English 3

Mathematics (50 Questions)

· Algebra
· Percentages & Ratios
· Equations
· Indices
· Mensuration
· Number Bases
· Sets & Venn Diagrams
· Statistics & Probability
· Geometry
· Trigonometry

General Knowledge (50 Questions)

· Nigerian History
· Geography
· Political Developments
· UNILORIN Knowledge
· States & Resources
· Current Affairs
· Nigerian Culture
· International Relations

---

🚦 Getting Started

Prerequisites

· Any modern web browser (Chrome, Firefox, Safari, Edge)
· Local server for development (recommended)

Installation

1. Clone the repository
   ```bash
   git clone https://github.com/yourusername/ilorin-prep.git
   cd ilorin-prep
   ```
2. Serve the files
   ```bash
   # Using Python
   python -m http.server 8000
   
   # Using Node.js (http-server)
   npx http-server
   
   # Using VS Code Live Server
   # Right-click index.html → Open with Live Server
   ```
3. Open your browser
   ```
   http://localhost:8000
   ```

File Protocol Notice

Important: Due to browser security restrictions, fetch() does not work with file:// protocol. Always serve the files using a local server (localhost) for the exam to load questions properly.

---

🎮 Usage Guide

For Students

1. Start at Home → Click "Start Practice"
2. Review the Guide → Read instructions and exam rules
3. Begin the CBT → Answer 100 questions within 60 minutes
4. Submit the Exam → Review your answers before final submission
5. View Results → See your score, percentage, and subject breakdown
6. Review Questions → Go through each question with explanations
7. Practice Again → Start a new session to improve

For Developers

Adding Questions

1. Navigate to /data/
2. Open the appropriate JSON file (english.json, mathematics.json, general_knowledge.json)
3. Follow the existing structure:
   ```json
   {
     "id": 1,
     "question": "Question text",
     "options": {
       "A": "Option A",
       "B": "Option B",
       "C": "Option C",
       "D": "Option D"
     },
     "answer": "A",
     "explanation": "Clear explanation of the correct answer.",
     "subject": "Subject Name",
     "difficulty": "medium"
   }
   ```
4. Ensure each question has a unique id within its file
5. The answer field must match one of the option keys (A, B, C, or D)

Modifying Exam Duration

In exam.html, find this line:

```javascript
examState.totalTime = 60; // Change this value (in minutes)
```

Changing Theme Colors

The CSS variables are defined in the :root selector of each page. Search for:

```css
--primary: #0b1a2b;
--accent: #2b6ed7;
--bg: #fbfcfd;
```

---

🔒 Privacy & Security

· No data collection - All data is stored locally in your browser
· No cookies - No tracking, no analytics
· No external API calls - Everything runs locally
· localStorage only - Exam progress and theme preference only

---

🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (git checkout -b feature/amazing-feature)
3. Commit your changes (git commit -m 'Add amazing feature')
4. Push to the branch (git push origin feature/amazing-feature)
5. Open a Pull Request

Guidelines

· Maintain the existing design language
· Keep it lightweight (no new frameworks)
· Test on multiple devices
· Follow the existing code style
· Update documentation as needed

---

🐛 Known Issues

Issue Status Workaround
fetch() doesn't work on file:// Won't fix Use local server
Timer resets on browser refresh By design Exam progress is saved

---

🧠 Key Concepts

Karios Exam Genius

This project is a precursor to Karios Exam Genius - a larger vision for smarter exam preparation. Ilorin Prep represents the first step toward building better digital tools that help students prepare, practice, understand their mistakes, and improve.

"This is only the beginning."

Zenith Web

The CBT experience was designed and built by Zenith Web, turning the teaching concept into a practical digital experience for students.

---

📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

👏 Credits

· Legacy - The teacher behind the preparation
· Zenith Web - Platform development
· UNILORIN - The university that inspired this project

---

📞 Contact

· Project Link: https://github.com/zenithweb111/ilorin-prep
· Zenith Web: zenithweb.vercel.app

---

🙏 Acknowledgments

· All the students whose feedback shaped this platform
· The UNILORIN community
· Open source libraries that made this possible

---

Made with ❤️ for UNILORIN students.

---

This project is not affiliated with or endorsed by the University of Ilorin. It is an independent preparation platform created to assist students in their Post-UTME preparation.