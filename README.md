# AI Social Content Agent

An automated multi-agent social media content generator, graphic renderer, and publisher built with FastAPI, LangGraph, React, and Playwright.

## Features
- Multi-platform copy generation (LinkedIn, X/Twitter, Facebook, Instagram, Threads) using Gemini or Mistral LLMs
- Brand-consistent HTML/CSS template rendering to PNG and multi-slide LinkedIn carousel PDFs via headless Playwright
- Human-in-the-loop text and design review workflow before publishing
- Direct publishing integrations for Meta (Facebook, Instagram, Threads), X/Twitter, and LinkedIn
- Built-in settings UI for brand kit styling, logo upload, and API key management

## Project Structure
- `ai-social-content-agent/backend` - FastAPI API, LangGraph workflow, LLM client, Playwright renderer, and platform clients
- `ai-social-content-agent/frontend` - React + Vite + Tailwind CSS dashboard

## Setup

### Backend
1. `cd ai-social-content-agent/backend`
2. `pip install -r requirements.txt`
3. `playwright install` (if Chromium is not already installed)
4. Copy `.env.example` to `.env` and add your `GEMINI_API_KEY` (or `MISTRAL_API_KEY`) and social platform tokens
5. `uvicorn app.main:app --reload`

### Frontend
1. `cd ai-social-content-agent/frontend`
2. `npm install`
3. `npm run dev`

## Usage
Open `http://localhost:5173` in your browser to generate posts, review copy and rendered designs, configure brand settings, and publish.
