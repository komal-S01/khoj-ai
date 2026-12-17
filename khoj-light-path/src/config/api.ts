// API Configuration for Khoj AI Backend
// Set VITE_API_URL (in .env locally, or in Vercel > Project > Settings > Environment Variables)
// to the public URL of your FastAPI backend, e.g. https://khoj-backend.onrender.com
export const API_CONFIG = {
  BASE_URL: (import.meta.env.VITE_API_URL || "http://localhost:8000").replace(/\/+$/, ""),
  ENDPOINTS: {
    FACE_SEARCH: "/face/search",
    AGE_PROGRESS: "/age/age_progress",
    CONTACT: "/contact",
  },
};

export const getApiUrl = (endpoint: string) => `${API_CONFIG.BASE_URL}${endpoint}`;
