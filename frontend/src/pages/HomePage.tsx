import { FormEvent, useCallback, useEffect, useState } from "react";
import { fetchPeople, loadPeople, PersonListItem } from "../api";
import PeopleTable from "../components/PeopleTable";

const PAGE_SIZE = 25;

export default function HomePage() {
  const [people, setPeople] = useState<PersonListItem[]>([]);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(0);
  const [countInput, setCountInput] = useState("100");
  const [loading, setLoading] = useState(false);
  const [loadingMore, setLoadingMore] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [message, setMessage] = useState<string | null>(null);

  const loadTable = useCallback(async (targetPage: number) => {
    setLoading(true);
    setError(null);
    try {
      const data = await fetchPeople(targetPage, PAGE_SIZE);
      setPeople(data.items);
      setPage(data.page);
      setTotalPages(data.total_pages);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Не удалось загрузить таблицу");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadTable(1);
  }, [loadTable]);

  async function handleLoad(event: FormEvent) {
    event.preventDefault();
    const count = Number(countInput);
    if (!Number.isFinite(count) || count < 1) {
      setError("Укажите корректное количество");
      return;
    }
    setLoadingMore(true);
    setError(null);
    setMessage(null);
    try {
      const result = await loadPeople(count);
      setMessage(`Загружено ${result.loaded} человек. Всего в базе: ${result.total_in_db}`);
      await loadTable(1);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Не удалось загрузить данные");
    } finally {
      setLoadingMore(false);
    }
  }

  return (
    <section>
      <h1>Люди в базе данных</h1>

      <form className="load-form" onSubmit={handleLoad}>
        <label htmlFor="count">Загрузить с API (количество)</label>
        <div className="load-row">
          <input
            id="count"
            type="number"
            min={1}
            value={countInput}
            onChange={(e) => setCountInput(e.target.value)}
          />
          <button type="submit" disabled={loadingMore}>
            {loadingMore ? "Загрузка..." : "Загрузить"}
          </button>
        </div>
      </form>

      {message && <p className="success">{message}</p>}
      {error && <p className="error">{error}</p>}

      {loading ? (
        <p>Загрузка таблицы...</p>
      ) : (
        <>
          <PeopleTable people={people} />
          <div className="pagination">
            <button
              type="button"
              disabled={page <= 1}
              onClick={() => loadTable(page - 1)}
            >
              Назад
            </button>
            <span>
              Страница {page} из {totalPages || 1}
            </span>
            <button
              type="button"
              disabled={page >= totalPages}
              onClick={() => loadTable(page + 1)}
            >
              Вперёд
            </button>
          </div>
        </>
      )}
    </section>
  );
}
