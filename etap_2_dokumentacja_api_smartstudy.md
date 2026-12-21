# Etap 2: Dokumentacja działających endpointów API – SmartStudy

**Temat projektu:** SmartStudy – aplikacja do organizacji nauki i zarządzania zadaniami  
**Wersja dokumentu:** 1.0  
**Repozytorium Git:** [https://github.com/LukaszSzachowicz/SmartStudy-PAWwP](https://github.com/LukaszSzachowicz/SmartStudy-PAWwP)  
**Autorzy:** Łukasz Szachowicz, Kacper Kajko, Szymon Naumowicz  

---

## 1. Informacje ogólne o backendzie

Backend aplikacji **SmartStudy** został zaimplementowany w języku **Python (3.11+)** z wykorzystaniem frameworka **Django 5** oraz **Django REST Framework (DRF)**, w oparciu o relacyjną bazę danych **SQLite**. W bazie danych utworzono i zmigrowano wszystkie modele zaprojektowane w Etapie 1 (`User`, `Subject`, `Task`, `StudySession`, `Goal`, `ProgressReport`) wraz z ich relacjami.

- **Prefiks REST API:** `/api/v1/`
- **Format wymiany danych:** `application/json`
- **Uwierzytelnianie:** Token Authentication (`Authorization: Token <klucz_tokenu>`)
- **Interaktywna dokumentacja OpenAPI (Swagger UI):** `http://127.0.0.1:8000/api/docs/`
- **Schemat OpenAPI:** `http://127.0.0.1:8000/api/schema/`
- **Panel administracyjny Django:** `http://127.0.0.1:8000/admin/`

---

## 2. Lista przygotowanych endpointów API

### 2.1. Uwierzytelnianie i profil użytkownika (`apps.accounts`)

| Lp. | Metoda HTTP | Adres endpointu | Przeznaczenie | Wymaga Auth | Kody statusu |
| :-- | :---------- | :-------------- | :------------ | :---------- | :----------- |
| 1 | `POST` | `/api/v1/auth/register/` | Rejestracja nowego konta użytkownika z walidacją hasła i wygenerowaniem tokenu | Nie | `201`, `400` |
| 2 | `POST` | `/api/v1/auth/login/` | Uwierzytelnienie użytkownika i pobranie tokenu dostępu | Nie | `200`, `400`, `401` |
| 3 | `POST` | `/api/v1/auth/logout/` | Wylogowanie użytkownika i usunięcie aktywnego tokenu z bazy | Tak | `204`, `401` |
| 4 | `GET` | `/api/v1/users/me/` | Pobranie danych profilowych aktualnie zalogowanego użytkownika | Tak | `200`, `401` |

### 2.2. Zarządzanie przedmiotami (`apps.tasks`)

| Lp. | Metoda HTTP | Adres endpointu | Przeznaczenie | Wymaga Auth | Kody statusu |
| :-- | :---------- | :-------------- | :------------ | :---------- | :----------- |
| 5 | `GET` | `/api/v1/subjects/` | Pobranie listy przedmiotów należących do zalogowanego użytkownika | Tak | `200`, `401` |
| 6 | `POST` | `/api/v1/subjects/` | Utworzenie nowego przedmiotu z walidacją nazwy i koloru HEX | Tak | `201`, `400`, `401` |
| 7 | `GET` | `/api/v1/subjects/{id}/` | Pobranie szczegółów wybranego przedmiotu | Tak | `200`, `401`, `404` |
| 8 | `PATCH` | `/api/v1/subjects/{id}/` | Częściowa edycja danych przedmiotu | Tak | `200`, `400`, `401`, `404` |
| 9 | `DELETE` | `/api/v1/subjects/{id}/` | Usunięcie przedmiotu (zadania powiązane zachowują historię przez `SET_NULL`) | Tak | `204`, `401`, `404` |

### 2.3. Zarządzanie zadaniami, podsumowania i kalendarz (`apps.tasks`)

| Lp. | Metoda HTTP | Adres endpointu | Przeznaczenie | Wymaga Auth | Kody statusu |
| :-- | :---------- | :-------------- | :------------ | :---------- | :----------- |
| 10 | `GET` | `/api/v1/tasks/` | Lista zadań z wyszukiwaniem i filtrowaniem (`?search=`, `subject`, `status`, `priority`, `due_after`, `due_before`, `overdue=true`) | Tak | `200`, `401` |
| 11 | `POST` | `/api/v1/tasks/` | Dodanie nowego zadania z walidacją danych i weryfikacją właściciela przedmiotu | Tak | `201`, `400`, `401` |
| 12 | `GET` | `/api/v1/tasks/summary/` | Zbiorcze podsumowanie zadań: liczba wszystkich, wykonanych, oczekujących, przeterminowanych oraz wskaźnik ukończenia | Tak | `200`, `401` |
| 13 | `GET` | `/api/v1/tasks/calendar/` | Zestawienie zadań zgrupowanych po datach terminów do widoku kalendarza (`?month=YYYY-MM`) | Tak | `200`, `400`, `401` |
| 14 | `GET` | `/api/v1/tasks/{id}/` | Pobranie szczegółowych informacji o konkretnym zadaniu | Tak | `200`, `401`, `404` |
| 15 | `PATCH` | `/api/v1/tasks/{id}/` | Częściowa edycja zadania (np. zmiana statusu automatycznie uzupełnia `completed_at`) | Tak | `200`, `400`, `401`, `404` |
| 16 | `DELETE` | `/api/v1/tasks/{id}/` | Usunięcie zadania użytkownika | Tak | `204`, `401`, `404` |

### 2.4. Endpointy pomocnicze i dokumentacyjne

| Lp. | Metoda HTTP | Adres endpointu | Przeznaczenie | Wymaga Auth | Kody statusu |
| :-- | :---------- | :-------------- | :------------ | :---------- | :----------- |
| 17 | `GET` | `/api/docs/` | Interaktywny interfejs Swagger UI do przeglądania i testowania API | Nie | `200` |
| 18 | `GET` | `/api/schema/` | Automatycznie generowany schemat OpenAPI 3.0 (`drf-spectacular`) | Nie | `200` |

---

## 3. Przykładowe żądania i odpowiedzi (JSON)

### 3.1. Rejestracja użytkownika (`POST /api/v1/auth/register/`)

**Żądanie:**
```json
{
  "username": "jan_student",
  "email": "jan@smartstudy.pl",
  "password": "StrongPassword123!"
}
```

**Odpowiedź (`201 Created`):**
```json
{
  "user": {
    "id": 1,
    "username": "jan_student",
    "email": "jan@smartstudy.pl",
    "is_active": true,
    "date_joined": "2026-12-21T20:10:00+01:00"
  },
  "token": "df0119772d4f8ed228ca9800edc4f878be75563d"
}
```

---

### 3.2. Logowanie użytkownika (`POST /api/v1/auth/login/`)

**Żądanie:**
```json
{
  "username": "jan_student",
  "password": "StrongPassword123!"
}
```

**Odpowiedź (`200 OK`):**
```json
{
  "token": "df0119772d4f8ed228ca9800edc4f878be75563d",
  "user": {
    "id": 1,
    "username": "jan_student",
    "email": "jan@smartstudy.pl",
    "is_active": true,
    "date_joined": "2026-12-21T20:10:00+01:00"
  }
}
```

---

### 3.3. Pobranie profilu zalogowanego użytkownika (`GET /api/v1/users/me/`)

**Nagłówek HTTP:**
```text
Authorization: Token df0119772d4f8ed228ca9800edc4f878be75563d
```

**Odpowiedź (`200 OK`):**
```json
{
  "id": 1,
  "username": "jan_student",
  "email": "jan@smartstudy.pl",
  "is_active": true,
  "date_joined": "2026-12-21T20:10:00+01:00"
}
```

**Odpowiedź w przypadku braku lub błędnego tokenu (`401 Unauthorized`):**
```json
{
  "detail": "Nie podano danych uwierzytelniających."
}
```

---

### 3.4. Utworzenie nowego przedmiotu (`POST /api/v1/subjects/`)

**Żądanie:**
```json
{
  "name": "Bazy danych",
  "description": "Projektowanie relacyjnych baz danych i optymalizacja zapytań SQL",
  "color_hex": "#2563EB",
  "semester": "2026/2027 Zima"
}
```

**Odpowiedź (`201 Created`):**
```json
{
  "id": 1,
  "name": "Bazy danych",
  "description": "Projektowanie relacyjnych baz danych i optymalizacja zapytań SQL",
  "color_hex": "#2563EB",
  "semester": "2026/2027 Zima",
  "created_at": "2026-12-21T20:15:12+01:00"
}
```

---

### 3.5. Utworzenie nowego zadania (`POST /api/v1/tasks/`)

**Żądanie:**
```json
{
  "subject": 1,
  "title": "Przygotować sprawozdanie z laboratorium 4",
  "description": "Wykonać analizę zapytań SQL i porównać indeksy B-Tree.",
  "due_date": "2026-12-28T23:59:00Z",
  "priority": "high",
  "status": "todo",
  "estimated_minutes": 120
}
```

**Odpowiedź (`201 Created`):**
```json
{
  "id": 1,
  "subject": 1,
  "subject_name": "Bazy danych",
  "title": "Przygotować sprawozdanie z laboratorium 4",
  "description": "Wykonać analizę zapytań SQL i porównać indeksy B-Tree.",
  "due_date": "2026-12-29T00:59:00+01:00",
  "priority": "high",
  "status": "todo",
  "estimated_minutes": 120,
  "actual_minutes": 0,
  "completed_at": null,
  "created_at": "2026-12-21T20:18:04+01:00",
  "updated_at": "2026-12-21T20:18:04+01:00"
}
```

---

### 3.6. Walidacja błędnych danych wejściowych (`POST /api/v1/tasks/`)

**Żądanie (niepoprawny priorytet, pusty tytuł, zerowy czas szacowany):**
```json
{
  "title": "",
  "priority": "urgent",
  "estimated_minutes": 0
}
```

**Odpowiedź (`400 Bad Request`):**
```json
{
  "title": [
    "To pole nie może być puste."
  ],
  "priority": [
    "\"urgent\" nie jest poprawnym wyborem."
  ],
  "estimated_minutes": [
    "Szacowany czas musi być większy niż 0 minut."
  ]
}
```

---

### 3.7. Aktualizacja statusu zadania (`PATCH /api/v1/tasks/1/`)

**Żądanie:**
```json
{
  "status": "done"
}
```

**Odpowiedź (`200 OK` – automatyczne zapisanie daty ukończenia `completed_at`):**
```json
{
  "id": 1,
  "subject": 1,
  "subject_name": "Bazy danych",
  "title": "Przygotować sprawozdanie z laboratorium 4",
  "description": "Wykonać analizę zapytań SQL i porównać indeksy B-Tree.",
  "due_date": "2026-12-29T00:59:00+01:00",
  "priority": "high",
  "status": "done",
  "estimated_minutes": 120,
  "actual_minutes": 0,
  "completed_at": "2026-12-21T20:22:30+01:00",
  "created_at": "2026-12-21T20:18:04+01:00",
  "updated_at": "2026-12-21T20:22:30+01:00"
}
```

---

### 3.8. Podsumowanie zadań (`GET /api/v1/tasks/summary/`)

**Odpowiedź (`200 OK`):**
```json
{
  "total": 1,
  "completed": 1,
  "pending": 0,
  "overdue": 0,
  "completion_rate": 100.0
}
```

---

### 3.9. Widok kalendarza zadań (`GET /api/v1/tasks/calendar/?month=2026-12`)

**Odpowiedź (`200 OK`):**
```json
{
  "month": "2026-12",
  "days": {
    "2026-12-29": [
      {
        "id": 1,
        "subject": 1,
        "subject_name": "Bazy danych",
        "title": "Przygotować sprawozdanie z laboratorium 4",
        "description": "Wykonać analizę zapytań SQL i porównać indeksy B-Tree.",
        "due_date": "2026-12-29T00:59:00+01:00",
        "priority": "high",
        "status": "done",
        "estimated_minutes": 120,
        "actual_minutes": 0,
        "completed_at": "2026-12-21T20:22:30+01:00",
        "created_at": "2026-12-21T20:18:04+01:00",
        "updated_at": "2026-12-21T20:22:30+01:00"
      }
    ]
  }
}
```

---

## 4. Informacja o przetestowanych endpointach

Działanie przygotowanych endpointów zostało zweryfikowane dwutorowo:
1. **Testy manualne w Swagger UI** (`/api/docs/`) – sprawdzenie poprawności autoryzacji tokenowej (`Authorization: Token <klucz>`), obsługa kodów błędów `401 Unauthorized`, `400 Bad Request` i `404 Not Found`, operacji CRUD oraz filtrowania.
2. **Testy automatyczne Django REST Framework (`APITestCase`)** – uruchomione poleceniem `python manage.py test` w module `apps/tasks/tests.py` (wynik: `Ran 1 test ... OK`), sprawdzające pełny przepływ MVP od rejestracji po zmianę statusu zadania i obliczenie statystyk.

### Zestawienie statusu testów

| Endpoint | Metody | Testy manualne (Swagger UI) | Testy automatyczne (`manage.py test`) | Status końcowy |
| :------- | :----- | :-------------------------- | :------------------------------------ | :------------- |
| `/api/v1/auth/register/` | `POST` | Przetestowany | Przetestowany | **Działa poprawnie** |
| `/api/v1/auth/login/` | `POST` | Przetestowany | – | **Działa poprawnie** |
| `/api/v1/auth/logout/` | `POST` | Przetestowany | – | **Działa poprawnie** |
| `/api/v1/users/me/` | `GET` | Przetestowany (200 oraz 401) | Przetestowany | **Działa poprawnie** |
| `/api/v1/subjects/` | `GET`, `POST` | Przetestowany | Przetestowany (`POST`) | **Działa poprawnie** |
| `/api/v1/subjects/{id}/` | `GET`, `PATCH`, `DELETE` | Przetestowany | – | **Działa poprawnie** |
| `/api/v1/tasks/` | `GET`, `POST` | Przetestowany | Przetestowany (`POST` + walidacja `400`) | **Działa poprawnie** |
| `/api/v1/tasks/{id}/` | `GET`, `PATCH`, `DELETE` | Przetestowany | Przetestowany (`PATCH`) | **Działa poprawnie** |
| `/api/v1/tasks/summary/` | `GET` | Przetestowany | Przetestowany | **Działa poprawnie** |
| `/api/v1/tasks/calendar/` | `GET` | Przetestowany | – | **Działa poprawnie** |
| `/api/docs/`, `/api/schema/` | `GET` | Przetestowany | – | **Działa poprawnie** |

### Zakres zaplanowany do kolejnych etapów

Endpointy modułów rozszerzonych (`/api/v1/study-sessions/`, `/api/v1/goals/`, `/api/v1/analytics/dashboard/`, `/api/v1/analytics/productivity/`, `/api/v1/analytics/estimate-time/`, `/api/v1/reports/generate/`) mają już przygotowaną warstwę bazy danych (tabele `study_sessions`, `goals`, `progress_reports`), a ich logika biznesowa oraz testy zostaną zrealizowane w kolejnym etapie projektu.