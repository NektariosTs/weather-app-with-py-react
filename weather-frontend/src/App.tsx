import React, { useEffect, useState } from "react";
import WeatherWidget from "./WeatherWidget";
import { Sun, Star } from "lucide-react";

interface WeatherHistory {
  temperature: number;
  time: string;
}

export default function App() {
  // -----------------------------
  // 1️⃣ State
  // -----------------------------
  const [isNight, setIsNight] = useState(false);
  const [showHistory, setShowHistory] = useState(false);
  const [history, setHistory] = useState<WeatherHistory[]>([]);

  // Stars for night - static
  const [stars] = useState<{ top: string; left: string }[]>(
    Array.from({ length: 20 }).map(() => ({
      top: `${Math.random() * 100}%`,
      left: `${Math.random() * 100}%`,
    }))
  );

  // -----------------------------
  // 2️⃣ Sync with Athens time
  // -----------------------------
  useEffect(() => {
    const updateTime = () => {
      const athensTimeStr = new Date().toLocaleTimeString("el-GR", {
        timeZone: "Europe/Athens",
        hour12: false,
      });
      const hour = parseInt(athensTimeStr.split(":")[0]);
      setIsNight(hour < 6 || hour > 18);
    };

    updateTime();
    const interval = setInterval(updateTime, 60 * 1000);
    return () => clearInterval(interval);
  }, []);

  // -----------------------------
  // 3️⃣ Fetch history
  // -----------------------------
  const fetchHistory = async () => {
    try {
      const res = await fetch(
        "http://localhost:8000/weather/history?city=Athens&months=6"
      );
      const data = await res.json();
      setHistory(data);
    } catch (err) {
      console.error(err);
    }
  };

  const bgClass = isNight
    ? "from-gray-900 via-blue-950 to-black"
    : "from-sky-300 via-sky-500 to-blue-600";

  return (
    <div
      className={`relative flex flex-col items-center justify-center min-h-screen bg-gradient-to-br ${bgClass} overflow-hidden transition-all duration-700`}
    >
      {/* 🌫 Gradient Orbs */}
      <div className="absolute w-[30rem] h-[30rem] bg-white/10 rounded-full blur-3xl top-10 left-10 animate-softMove"></div>
      <div className="absolute w-[36rem] h-[36rem] bg-indigo-500/20 rounded-full blur-3xl bottom-10 right-10 animate-slow-pulse"></div>

      {/* ☀️ ή 🌙 */}
      {isNight ? (
        <>
          {stars.map((star, i) => (
            <div
              key={i}
              className="absolute bg-white rounded-full animate-twinkle"
              style={{ width: "2px", height: "2px", top: star.top, left: star.left }}
            />
          ))}
          <div className="absolute shooting-star"></div>
          <div className="absolute top-16 right-24 animate-twinkle-slow">
            <Star size={50} color="white" />
          </div>
        </>
      ) : (
        <>
          {Array.from({ length: 4 }).map((_, i) => (
            <div
              key={i}
              className="absolute bg-white/40 rounded-full blur-2xl animate-cloud"
              style={{
                width: `${200 + Math.random() * 200}px`,
                height: `${60 + Math.random() * 40}px`,
                top: `${10 + i * 20}%`,
                left: `${Math.random() * 100}%`,
                animationDelay: `${i * 3}s`,
              }}
            />
          ))}
          <div className="absolute top-16 right-24 animate-sunrise">
            <Sun size={80} color="#FFD93D" />
          </div>
        </>
      )}

      {/* 🌤 Weather Widget + Button Wrapper */}
      <div className="relative z-10 flex flex-col items-center">
        <WeatherWidget />

        {/* 🟦 Show History Button */}
        <button
          className="mt-4 px-5 py-2 bg-white/20 backdrop-blur-md rounded-lg hover:bg-white/40 transition duration-300 shadow-md text-purple-300 font-semibold"
          onClick={() => {
            if (!showHistory) fetchHistory();
            setShowHistory(!showHistory);
          }}
        >
          {showHistory ? "Hide History" : "Show History"}
        </button>

        {/* 📜 History Dropdown */}
        <div
          className={`absolute top-full mt-2 w-[480px] max-h-48 overflow-y-auto bg-white/20 backdrop-blur-md rounded-lg p-3 shadow-lg space-y-1 transform transition-all duration-500 origin-top ${
            showHistory ? "scale-y-100 opacity-100" : "scale-y-0 opacity-0"
          }`}
        >
          {history.map((h, i) => (
            <div
              key={i}
              className="flex justify-between text-sm text-purple-300 py-1 border-b border-white/30 last:border-b-0"
            >
              <span>{new Date(h.time).toLocaleString("el-GR")}</span>
              <span>{h.temperature}°C</span>
            </div>
          ))}
        </div>
      </div>

      {/* 🔹 CSS Animations */}
      <style>
        {`
          @keyframes slowPulse { 0%,100% {opacity:0.3;transform:scale(1);} 50%{opacity:0.7;transform:scale(1.1);} }
          .animate-slow-pulse { animation: slowPulse 6s ease-in-out infinite; }
          @keyframes softMove {0%,100%{transform:translateY(0) translateX(0);}50%{transform:translateY(20px) translateX(20px);} }
          .animate-softMove { animation: softMove 10s ease-in-out infinite; }
          @keyframes twinkle {0%,100%{opacity:0.2;}50%{opacity:1;} }
          .animate-twinkle { animation: twinkle 3s ease-in-out infinite; }
          .animate-twinkle-slow { animation: twinkle 6s ease-in-out infinite; }
          @keyframes sunrise {0%,100%{transform:translateY(0) rotate(0deg);}50%{transform:translateY(-10px) rotate(5deg);} }
          .animate-sunrise { animation: sunrise 5s ease-in-out infinite; }
          @keyframes cloudMove {0%{transform:translateX(-10vw);opacity:0.6;}50%{opacity:1;}100%{transform:translateX(110vw);opacity:0.6;} }
          .animate-cloud { animation: cloudMove 60s linear infinite; }
          @keyframes shooting {0%{transform:translate(0,0) rotate(45deg);opacity:1;}100%{transform:translate(400px,200px) rotate(45deg);opacity:0;} }
          .shooting-star { position:absolute; top:50px; left:50px; width:100px; height:2px; background:linear-gradient(90deg, white, transparent); border-radius:9999px; opacity:0; animation:shooting 3s ease-in-out infinite; animation-delay:4s; }
        `}
      </style>
    </div>
  );
}
