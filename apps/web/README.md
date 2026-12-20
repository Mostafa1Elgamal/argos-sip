# Argos_SIP — Front-End

The front-end web application for **Argos_SIP**, an automated academic research paper and citation verification platform.

---

## Overview

Argos_SIP helps reviewers automatically analyze academic papers, validate citations, and track verification states in real time.

This directory contains the client-side application responsible for:

- Uploading and submitting academic papers for verification.
- Displaying real-time processing states and progress updates.
- Presenting structured verification reports and citation checks.
- System adminstration dashboard
- Communicating with the Back-end REST APIs and AI verification services.

---

## Tech Stack

- **Framework:** React (with Vite)
- **Routing:** React Router
- **Server State & Data Fetching:** TanStack React Query
- **Client State Management:** Redux Toolkit / Context API _(update as used)_
- **Forms & Validation:** React Hook Form
- **Styling:** Tailwind CSS _(or styled-components)_
- **React-pdf** For pdf display and highlights handling

---

## Architecture & Folder Structure

The project follows a clean, unidirectional data flow (`services` → `hooks` → `UI components`):

```text
src/
├── services/   # REST API calls and schema handlers
├── hooks/             # Custom React Query & state hooks
├── ui/        # Reusable UI components
├── features/          # Feature-based modules (auth, upload, reports, etc.)
├── pages/             # Route-level page components
└── utils/ # Helper functions and constants
└── contexts/  context api custom providers and hooks

```

---

## Getting Started

### Prerequisites

- Node.js (v18+ recommended)
- npm or yarn

### Installation

1. **Clone the repository:**

   ```bash
   git clone <REPO_URL>
   cd <REPO_FOLDER_NAME>
   ```

2. **Install dependencies:**

   ```bash
   npm install
   ```

3. **Environment Variables:**
   Create a `.env` file in the root directory and configure the required variables:

   ```env
   VITE_API_BASE_URL=http://localhost:<PORT>/api
   ```

4. **Run the development server:**
   ```bash
   npm run dev
   ```

---

## Available Scripts

| Command           | Description                           |
| :---------------- | :------------------------------------ |
| `npm run dev`     | Starts the Vite development server    |
| `npm run build`   | Builds the application for production |
| `npm run preview` | Previews the production build locally |
| `npm run lint`    | Runs ESLint to check code quality     |

---

## Team & Collaboration

Argos_SIP is a multidisciplinary graduation project organized into separate repositories per discipline under our GitHub Organization:

- **Front-End:** React web interface
- **Back-End:** REST APIs & database management
- **AI Team:** Automated paper & citation verification engine
- **UI/UX:** Design system and prototypes

---

## License

This project is developed as part of our fourth-year Computer Science graduation project.
