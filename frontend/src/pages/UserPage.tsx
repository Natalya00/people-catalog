import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { fetchPerson, PersonDetail } from "../api";

const FIELD_LABELS: Record<string, string> = {
  LastName: "Фамилия",
  FirstName: "Имя",
  FatherName: "Отчество",
  Gender: "Пол (исходный)",
  DateOfBirth: "Дата рождения",
  YearsOld: "Возраст",
  Phone: "Телефон",
  Email: "Email",
  Address: "Адрес",
  City: "Город",
  Region: "Регион",
  Country: "Страна",
  Login: "Логин",
  PasportNum: "Паспорт",
  inn_fiz: "ИНН (физ. лицо)",
  snils: "СНИЛС",
};

export default function UserPage() {
  const { id } = useParams();
  const [person, setPerson] = useState<PersonDetail | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const personId = Number(id);
    if (!Number.isFinite(personId)) {
      setError("Некорректный идентификатор");
      return;
    }
    fetchPerson(personId)
      .then(setPerson)
      .catch((err) =>
        setError(err instanceof Error ? err.message : "Человек не найден"),
      );
  }, [id]);

  if (error) {
    return (
      <section>
        <p className="error">{error}</p>
        <Link to="/">На главную</Link>
      </section>
    );
  }

  if (!person) {
    return <p>Загрузка...</p>;
  }

  return (
    <section className="profile">
      <h1>
        {person.first_name} {person.last_name}
      </h1>
      <p className="muted">ID: {person.id}</p>

      <div className="card">
        <h2>Основные данные</h2>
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
      </div>

      <div className="card">
        <h2>Все поля из API</h2>
        <dl>
          {Object.entries(person.raw_data).map(([key, value]) => (
            <div key={key} className="detail-row">
              <dt>{FIELD_LABELS[key] ?? key}</dt>
              <dd>{String(value)}</dd>
            </div>
          ))}
        </dl>
      </div>

      <Link to="/">← Назад к списку</Link>
    </section>
  );
}
