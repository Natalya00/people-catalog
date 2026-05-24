import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { fetchRandomPerson, PersonDetail } from "../api";

export default function RandomPage() {
  const [person, setPerson] = useState<PersonDetail | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    setError(null);
    fetchRandomPerson()
      .then(setPerson)
      .catch((err) =>
        setError(err instanceof Error ? err.message : "Не удалось получить человека"),
      )
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <p>Загрузка случайного человека...</p>;
  }

  if (error || !person) {
    return (
      <section>
        <p className="error">{error ?? "Нет данных"}</p>
        <Link to="/">На главную</Link>
      </section>
    );
  }

  return (
    <section className="profile">
      <h1>Случайный человек</h1>
      <p className="muted">Обновите страницу, чтобы получить другого человека</p>

      <div className="card">
        <h2>
          {person.first_name} {person.last_name}
        </h2>
        <dl>
          <dt>Пол</dt>
          <dd>{person.gender}</dd>
          <dt>Телефон</dt>
          <dd>{person.phone}</dd>
          <dt>Email</dt>
          <dd>{person.email}</dd>
          <dt>Место проживания</dt>
          <dd>{person.address}</dd>
        </dl>
        <Link to={`/user/${person.id}`}>Полный профиль</Link>
      </div>
    </section>
  );
}
