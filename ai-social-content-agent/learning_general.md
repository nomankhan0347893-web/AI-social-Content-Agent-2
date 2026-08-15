# AI Social Content Agent — Complete Technical Guide & Architecture

Welcome to the comprehensive architecture and learning guide for the **AI Social Content Agent**. This document explains every technology, file, workflow step, concept, and connectivity path in the codebase from start to finish.

---

## 1. Project Overview & Tech Stack

This application is an intelligent, multi-agent AI system that transforms a user's rough idea into platform-tailored social media posts (LinkedIn, Twitter, Facebook) complete with human-like text, structured stats, custom brand styling, and high-resolution visual cards or multi-slide PDF carousels.

### Technology Stack:
- **Frontend**: React (Vite), React Router DOM, TailwindCSS, Framer Motion (animations), Lucide React (icons).
- **Backend API**: Python 3.10+, FastAPI, Uvicorn, Pydantic.
- **AI & Orchestration**: LangChain, LangGraph state management, LLM Client (Mistral/OpenAI/Gemini).
- **Headless Browser Rendering**: Playwright (Python async API) isolated in a dedicated subprocess.
- **Templates**: HTML5, Vanilla CSS (Glassmorphism design system), Tailwind CDN, Jinja-style token substitution.

---

## 2. End-to-End Workflow & Data Flow

Below is the complete step-by-step pipeline of what happens when a user submits an idea:

```
[ User Input in React UI ] 
           │
           ▼
[ POST /api/posts/generate ] ──► [ Text Agent (LLM) ] 
                                          │
                                          ├─► Generates Human Story Text
                                          └─► Extracts Topic Headings & Stats
                                          │
                                          ▼
[ Review Text Screen ] ◄─────── [ Save to PostState ]
           │
  (Approve Text)
           │
           ▼
[ POST /api/posts/mock_post_123/review-text ] ──► [ Design Agent (LLM) ]
                                                          │
                                                          ├─► Generates Layout Config
                                                          └─► Compiles HTML Templates
                                                          │
                                                          ▼
[ PNG / PDF File ] ◄─────── [ Playwright Worker Subprocess ]
           │
           ▼
[ Review Design Screen (React UI) ]
           │
     (Click Publish)
           │
           ▼
[ Publishing Agent ] ──► [ Social Media APIs (LinkedIn, Twitter, Facebook) ]
```

---

## 3. Detailed File Connectivity & Roles

### 📱 Frontend Layer (`frontend/src/`)
- **`App.jsx`**: 
  - **Role**: The core single-page application component.
  - **Key Routes**:
    - `/generate` (`GeneratePost`): Input text area, platform checkboxes, LinkedIn format radio options (Single Image vs PDF Carousel), material attachments.
    - `/review-text` (`ReviewText`): Displays AI-generated story text per platform. Allows requesting revisions or approving.
    - `/review-design` (`ReviewDesign`): Displays rendered PNG designs or embeds interactive PDF carousel viewers (`<iframe>`).
    - `/settings` (`SettingsPage`): Manage company name, logo upload, tone of voice, and primary/secondary/accent colors.

---

### ⚙️ Backend Core & Routing (`backend/app/`)
- **`main.py`**:
  - **Role**: FastAPI app entry point.
  - **Responsibilities**: Configures CORS middleware, mounts `/static` directory for rendered image/PDF assets, registers API routers (`/api/posts`, `/api/settings`).

- **`api/routes/posts.py`**:
  - **Role**: Main post generation API endpoints.
  - **Endpoints**:
    - `POST /api/posts/generate`: Triggers `text_agent.py` to create initial post copy and template data.
    - `POST /api/posts/{id}/review-text`: Re-runs `text_agent.py` if feedback is provided, or triggers `design_agent.py` upon approval.
    - `POST /api/posts/{id}/publish`: Triggers `publishing_agent.py`.

- **`api/routes/settings.py`**:
  - **Role**: Brand kit management and logo upload handler.

---

### 🧠 LangGraph State & AI Agents (`backend/app/`)
- **`graph/state.py`**:
  - **Role**: Defines `PostState` (TypedDict) passed between agents:
    ```python
    class PostState(TypedDict):
        user_idea: str
        target_platforms: List[str]
        linkedin_format: str
        generated_text: Dict[str, str]      # { 'linkedin': '...' }
        template_data: Dict[str, dict]      # { 'linkedin': { 'heading_text': '...', 'card_1_title': '...' } }
        generated_designs: Dict[str, str]   # { 'linkedin': 'http://127.0.0.1:8000/static/designs/...' }
        published_links: Dict[str, str]
    ```

- **`agents/text_agent.py`**:
  - **Role**: Story writer and structured feature extractor.
  - **How it works**: Invokes the LLM with a strict JSON schema prompt. Returns raw conversational story text for the post AND extracts dynamic template fields (`heading_text`, `brand_tagline`, `status_label`, stats cards).

- **`agents/design_agent.py`**:
  - **Role**: Visual design orchestrator.
  - **How it works**: 
    1. Prompts LLM for layout preferences (`layout_class`, `text_alignment`, `heading_class`).
    2. Loads platform-specific HTML layout template (`linkedin.html`, `facebook.html`, `twitter.html`, `premium_template.html`).
    3. Replaces Jinja-style placeholders (`{{heading_text}}`, `{{body_text}}`, `{{primary_color}}`, etc.) with `template_data` + brand kit variables.
    4. For **PDF Carousels**: Splits story text into multi-page slides, extracts inner body content, wraps pages with `break-after: page`, and sends to `render_html_to_pdf`.
    5. For **Single Images**: Sends rendered HTML string to `render_html_to_image`.

- **`agents/publishing_agent.py`**:
  - **Role**: Publishes posts via platform REST APIs or returns simulated post links.

---

### 🎨 Rendering Engine & Subprocess (`backend/app/services/`)
- **`services/renderer.py`**:
  - **Role**: Subprocess manager.
  - **Why Subprocess?**: Running Playwright directly inside Uvicorn's `asyncio` event loop on Windows can cause loop collision crashes. Running `playwright_worker.py` in a separate `subprocess.run()` process isolates browser rendering cleanly.

- **`services/playwright_worker.py`**:
  - **Role**: Headless browser automation worker.
  - **How it works**: Receives temporary HTML file path, output path, width, height. Launches Playwright Chromium, sets viewport, waits for rendering, and calls `page.screenshot()` (for PNGs) or `page.pdf()` (for carousels).

---

### 📄 Glassmorphism Design System Templates (`backend/app/templates/layouts/`)
- **`linkedin.html`** (1080x1080 / 1080x1350)
- **`facebook.html`** (1080x1350)
- **`twitter.html`** (1200x675)
- **`premium_template.html`** (Generic Fallback)

#### 🌟 Advanced Glassmorphism CSS Decorative Architecture:
Each template uses an advanced 100% full-bleed multi-layer CSS decorative stack:
1. `.mesh`: Full-bleed radial color gradients (LinkedIn Blue, Facebook Blue, Twitter Monochrome, Emerald).
2. `.glass-base`: Frosted glass blur effect (`backdrop-filter: blur(26px)`).
3. `.beam`: Soft diagonal ambient light beams (`transform: rotate(20deg)`).
4. `.orb`: Glowing blurred light spheres (`radial-gradient`).
5. `.orbit`: Subtle circular orbit ring with a glowing particle dot.
6. `.grid-overlay`: Hairline subtle grid pattern overlay.
7. `.glass-panel`: Glass container wrapping the body story text (`background: rgba(255,255,255,0.035); border: 1px solid rgba(255,255,255,0.09); p-6 md:p-8`).

---

## 4. Key Concepts & Technical Insights

### 1. Structured AI Extraction
Rather than having two separate prompts for writing copy and generating stats, `text_agent.py` instructs the LLM to output a single structured JSON response. This ensures that post copy, topic headings, taglines, and stats cards stay 100% aligned with the core user idea.

### 2. Full-Bleed Flexbox Layout
To prevent black empty spaces around or below rendered cards, all templates enforce:
```css
html, body {
    width: 100%;
    height: 100%;
    margin: 0;
    padding: 0;
}
```
The master wrapper container uses `<div class="relative flex-1 flex flex-col w-full h-full p-10 z-10">`, ensuring the glass panel and decorative layers stretch edge-to-edge across any viewport resolution.

### 3. Multi-Page PDF Carousel Generation
When LinkedIn Carousel is selected:
- Text is split into structured slides (Cover $\rightarrow$ Insight $\rightarrow$ Conclusion & CTA).
- Inner body HTML templates are extracted to avoid nested `<!DOCTYPE html>` document collisions.
- Page break container divs (`break-after: page; page-break-after: always; width: 1080px; height: 1350px; display: flex; flex-direction: column;`) ensure Playwright renders each slide onto a dedicated page of the output `.pdf` file.
- The React frontend inspects `.endsWith('.pdf')` to render an interactive `<iframe>` PDF carousel viewer with a direct download button.

---

## 5. Summary Cheat Sheet

| Task | Core File | Key Concept |
| :--- | :--- | :--- |
| Change React UI / Review Flow | `frontend/src/App.jsx` | React Router + Framer Motion + API Fetch |
| Adjust API Endpoints | `backend/app/api/routes/posts.py` | FastAPI Routes + DB State |
| Tweak Story / Heading AI Generation | `backend/app/agents/text_agent.py` | LangChain LLM + JSON Schema Prompting |
| Adjust Design Layouts & Placeholders | `backend/app/agents/design_agent.py` | Jinja-style Token Replacement + PDF Carousel Splitting |
| Edit Card Styles & Glass Effects | `backend/app/templates/layouts/*.html` | Vanilla CSS Glassmorphism + Full-bleed Flexbox |
| Fix Image/PDF Browser Rendering | `backend/app/services/playwright_worker.py` | Playwright Async Chromium Subprocess |

*Created for the AI Social Content Agent project.*
