# 🎬 Netflix Clone

A full-stack Netflix Clone built with **React**, **Node.js/Express**, **PostgreSQL**, and the **TMDB API**.

## 🚀 Live Demo

🔗 **[View Live App](https://client-tau-mauve-12.vercel.app)**

| Service  | URL |
|----------|-----|
| Frontend | [https://client-tau-mauve-12.vercel.app](https://client-tau-mauve-12.vercel.app) |
| Backend  | [https://server-chi-sable.vercel.app](https://server-chi-sable.vercel.app) |

## ✨ Features

- 🔐 **User Authentication** — Register & Login with JWT-based auth
- 🎥 **Browse Movies & TV Shows** — Powered by TMDB API
- 🔍 **Search** — Real-time search with debounce
- 📋 **My List** — Add/remove favorites (persisted in PostgreSQL)
- 🎬 **Trailers** — Watch YouTube trailers in-app
- 📱 **Responsive Design** — Works on all screen sizes
- 🎯 **Genre & Language Filters** — Browse by category

## 🛠️ Tech Stack

| Layer      | Technology |
|------------|------------|
| Frontend   | React 19, Vite, Tailwind CSS |
| Backend    | Node.js, Express |
| Database   | PostgreSQL (Aiven Cloud) |
| Auth       | JWT + bcrypt |
| API        | TMDB (The Movie Database) |
| Deployment | Vercel |

## 📁 Project Structure

```
Netflix/
├── client/          # React frontend (Vite)
│   ├── src/
│   │   ├── components/   # Banner, Navbar, Row, MovieModal
│   │   ├── pages/        # Home, Browse, MyList, Login, Register
│   │   ├── services/     # API service layer
│   │   └── ...
│   └── vercel.json       # Client-side routing config
├── server/          # Express backend
│   ├── routes/      # Auth & Favorites API routes
│   ├── middleware/   # JWT auth middleware
│   ├── db/          # PostgreSQL connection pool
│   └── vercel.json  # Serverless deployment config
```

## 🏃 Running Locally

### Prerequisites
- Node.js 18+
- PostgreSQL database (or Aiven cloud instance)
- TMDB API key

### Backend
```bash
cd server
cp .env.example .env    # Fill in your DATABASE_URL, JWT_SECRET
npm install
npm run dev
```

### Frontend
```bash
cd client
# Create .env with VITE_TMDB_API_KEY and VITE_API_URL
npm install
npm run dev
```

## 📄 License

This project is for educational purposes.
