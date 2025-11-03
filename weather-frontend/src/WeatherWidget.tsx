import React, { useEffect, useState } from "react";
import { Sun, Cloud, CloudRain, Moon } from "lucide-react";

interface WeatherData {
  city: string;
  temperature: number;
  windspeed: number;
  time: string; // from backend
  condition: "sunny" | "rain" | "cloudy";
}

export default function WeatherWidget() {
  // -----------------------------
  // 1️⃣ State
  // -----------------------------
  const now = new Date();
  const athensTimeStr = now.toLocaleTimeString("el-GR", {
    timeZone: "Europe/Athens",
    hour12: false, 
  });
  const initialHour = parseInt(athensTimeStr.split(":")[0]);

  const [localTime, setLocalTime] = useState<string>(athensTimeStr);
  const [isNight, setIsNight] = useState<boolean>(initialHour < 6 || initialHour > 18);
  const [weather, setWeather] = useState<WeatherData | null>(null);
  const [loading, setLoading] = useState(true);
  const [showHistory, setShowHistory] = useState(false);
  const [history, setHistory] = useState<WeatherData[]>([]);

  // -----------------------------
  // 2️⃣ Stars positions
  // -----------------------------
  const [stars] = useState<{ top: string; left: string }[]>(
    Array.from({ length: 20 }).map(() => ({
      top: `${Math.random() * 100}%`,
      left: `${Math.random() * 100}%`,
    }))
  );

  // -----------------------------
  // 3️⃣ Fetch weather & history
  // -----------------------------
  const fetchWeather = async () => {
    try {
      const res = await fetch("http://localhost:8000/weather?city=Athens");
      const data: WeatherData = await res.json();
      setWeather(data);
      localStorage.setItem("weatherData", JSON.stringify(data));
      if (loading) setLoading(false);
    } catch (err) {
      console.error(err);
      if (loading) setLoading(false);
    }
  };

  const fetchHistory = async () => {
    try {
      const res = await fetch("http://localhost:8000/weather/history?city=Athens&months=6");
      const data: WeatherData[] = await res.json();
      setHistory(data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    const saved = localStorage.getItem("weatherData");
    if (saved) {
      setWeather(JSON.parse(saved));
      setLoading(false);
    }

    fetchWeather();
    const weatherInterval = setInterval(fetchWeather, 15 * 60 * 1000);

    const timeInterval = setInterval(() => {
      const now = new Date();
      const athensTimeStr = now.toLocaleTimeString("el-GR", {
        timeZone: "Europe/Athens",
        hour12: false,
      });
      setLocalTime(athensTimeStr);

      const hour = parseInt(athensTimeStr.split(":")[0]);
      setIsNight(hour < 6 || hour > 18);
    }, 1000);

    return () => {
      clearInterval(weatherInterval);
      clearInterval(timeInterval);
    };
  }, []);

  // -----------------------------
  // 4️⃣ Loading / error
  // -----------------------------
  if (loading || !weather)
    return (
      <div className="flex justify-center items-center p-8 bg-blue-100 rounded-xl shadow-md w-[520px] h-[380px]">
        Loading...
      </div>
    );

  // -----------------------------
  // 5️⃣ Background & icon
  // -----------------------------
  let bgClass =
    !isNight
      ? "from-sky-300 via-sky-500 to-blue-600 text-white"
      : "from-gray-900 via-blue-900 to-black text-white";
  let Icon = !isNight ? Sun : Moon;

  if (weather.condition === "rain") {
    bgClass = isNight
      ? "from-blue-800 via-blue-700 to-gray-700"
      : "from-blue-500 via-blue-600 to-gray-400";
    Icon = CloudRain;
  } else if (weather.condition === "cloudy") {
    bgClass = isNight
      ? "from-gray-700 via-gray-800 to-gray-900"
      : "from-gray-400 via-gray-500 to-gray-600";
    Icon = Cloud;
  }

  // -----------------------------
  // 6️⃣ Rain drops
  // -----------------------------
  const rainDrops =
    weather.condition === "rain"
      ? Array.from({ length: 10 }).map((_, i) => (
          <div
            key={i}
            className="absolute bg-white/70 rounded-full"
            style={{
              width: "2px",
              height: "8px",
              left: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
              animation: `rainFall ${1 + Math.random()}s linear infinite`,
              animationDelay: `${Math.random() * 1}s`,
            }}
          />
        ))
      : null;

  // -----------------------------
  // 7️⃣ Clouds
  // -----------------------------
  const clouds =
    !isNight &&
    Array.from({ length: 3 }).map((_, i) => (
      <div
        key={i}
        className="absolute bg-white/60 rounded-full blur-2xl animate-cloud"
        style={{
          width: `${180 + Math.random() * 100}px`,
          height: `${50 + Math.random() * 20}px`,
          top: `${10 + i * 30}%`,
          left: `${Math.random() * 100}%`,
          animationDelay: `${i * 5}s`,
        }}
      />
    ));

  // -----------------------------
  // 8️⃣ Render
  // -----------------------------
  return (
    <div
      className={`relative p-8 text-white rounded-2xl w-[520px] h-[380px] bg-gradient-to-br ${bgClass} flex flex-col justify-between overflow-hidden backdrop-blur-md transition-all duration-700 shadow-[0_20px_50px_rgba(0,0,0,0.4)]`}
    >
      {rainDrops}
      {clouds}
      {isNight &&
        stars.map((star, i) => (
          <div
            key={i}
            className="absolute bg-white rounded-full animate-twinkle"
            style={{
              width: "2px",
              height: "2px",
              top: star.top,
              left: star.left,
            }}
          />
        ))}

      <div className="flex justify-between items-center z-10 relative">
        <h2 className="text-2xl font-bold drop-shadow-md">{weather.city}</h2>
        <div className="animate-float">
          <Icon size={60} color="white" />
        </div>
      </div>

      <div className="flex flex-col mt-4 z-10 relative">
        <p className="text-5xl font-bold">{weather.temperature}°C</p>
        <p className="text-lg mt-1">Wind: {weather.windspeed} m/s</p>
      </div>

      {/* Current time in Athens */}
      <p className="mt-2 text-lg z-10 relative opacity-90">{localTime}</p>

   

      <style>
        {`
          @keyframes rainFall {
            0% { transform: translateY(0); opacity: 0.8; }
            100% { transform: translateY(100px); opacity: 0; }
          }

          @keyframes twinkle {
            0%, 100% { opacity: 0.3; }
            50% { opacity: 1; }
          }

          @keyframes cloudMove {
            0% { transform: translateX(-10vw); opacity: 0.8; }
            50% { opacity: 1; }
            100% { transform: translateX(110vw); opacity: 0.8; }
          }
          .animate-cloud { animation: cloudMove 40s linear infinite; }

          @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
          }
          .animate-float { animation: float 6s ease-in-out infinite; }

          .animate-twinkle { animation: twinkle 3s ease-in-out infinite; }
        `}
      </style>
    </div>
  );
}
