import { Link } from "react-router-dom";
import { PersonListItem } from "../api";

interface Props {
  people: PersonListItem[];
}

export default function PeopleTable({ people }: Props) {
  if (people.length === 0) {
    return <p>База пуста. Загрузите людей с внешнего API.</p>;
  }

  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Пол</th>
            <th>Имя</th>
            <th>Фамилия</th>
            <th>Телефон</th>
            <th>Email</th>
            <th>Место проживания</th>
            <th>Профиль</th>
          </tr>
        </thead>
        <tbody>
          {people.map((person) => (
            <tr key={person.id}>
              <td>{person.gender}</td>
              <td>{person.first_name}</td>
              <td>{person.last_name}</td>
              <td>{person.phone}</td>
              <td>{person.email}</td>
              <td>{person.address}</td>
              <td>
                <Link to={`/user/${person.id}`}>Открыть</Link>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
