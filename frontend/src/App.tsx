import { Link, Route, Routes } from "react-router-dom";
import HomePage from "./pages/HomePage";
import RandomPage from "./pages/RandomPage";
import UserPage from "./pages/UserPage";

export default function App() {
  return (
    <div className="app">
      <header className="header">
        <Link to="/" className="logo">
          База случайных людей
        </Link>
        <nav>
          <Link to="/">Главная</Link>
          <Link to="/random">Случайный человек</Link>
        </nav>
      </header>
      <main className="main">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/user/:id" element={<UserPage />} />
          <Route path="/random" element={<RandomPage />} />
        </Routes>
      </main>
    </div>
  );
}
