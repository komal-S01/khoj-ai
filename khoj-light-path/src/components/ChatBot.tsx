import { useEffect } from "react";

// Chatbase chatbot ID. Set VITE_CHATBASE_ID in .env (local) or in
// Vercel > Settings > Environment Variables. Without it, no chatbot is loaded.
const CHATBASE_ID = import.meta.env.VITE_CHATBASE_ID as string | undefined;
const CHATBASE_SCRIPT = "https://www.chatbase.co/embed.min.js";

declare global {
  interface Window {
    chatbase?: any;
  }
}

const Chatbot = () => {
  useEffect(() => {
    if (!CHATBASE_ID) return; // chatbot not configured: skip instead of crashing the page
    if (document.getElementById(CHATBASE_ID)) return; // already loaded

    // Check if already initialized
    if (!window.chatbase || window.chatbase("getState") !== "initialized") {
      window.chatbase = (...args: any) => {
        if (!window.chatbase.q) window.chatbase.q = [];
        window.chatbase.q.push(args);
      };
      window.chatbase = new Proxy(window.chatbase, {
        get(target, prop) {
          if (prop === "q") return target.q;
          return (...args: any) => target(prop, ...args);
        },
      });
    }

    // Load the Chatbase embed script
    const onLoad = () => {
      const script = document.createElement("script");
      script.src = CHATBASE_SCRIPT;
      script.id = CHATBASE_ID;
      script.setAttribute("domain", "www.chatbase.co");
      document.body.appendChild(script);
    };

    // Load immediately if page loaded, else wait for load event
    if (document.readyState === "complete") {
      onLoad();
    } else {
      window.addEventListener("load", onLoad);
      return () => window.removeEventListener("load", onLoad);
    }
  }, []);

  return null; // no UI needed; Chatbase injects the floating button
};

export default Chatbot;
