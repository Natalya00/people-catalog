export interface PersonListItem {
  id: number;
  gender: string;
  first_name: string;
  last_name: string;
  phone: string;
  email: string;
  address: string;
}

export interface PersonDetail extends PersonListItem {
  raw_data: Record<string, unknown>;
}

export interface PaginatedPeople {
  items: PersonListItem[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

async function request<T>(url: string, init?: RequestInit): Promise<T> {
  const response = await fetch(url, init);
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.detail ?? "Ошибка запроса");
  }
  return response.json();
}

export function fetchPeople(page: number, pageSize: number) {
  return request<PaginatedPeople>(
    `/api/people?page=${page}&page_size=${pageSize}`,
  );
}

export function loadPeople(count: number) {
  return request<{ loaded: number; total_in_db: number }>("/api/people/load", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ count }),
  });
}

export function fetchPerson(id: number) {
  return request<PersonDetail>(`/api/people/${id}`);
}

export function fetchRandomPerson() {
  return request<PersonDetail>("/api/people/random");
}
