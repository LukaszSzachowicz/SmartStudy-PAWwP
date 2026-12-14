# Etap 1: Specyfikacja projektu – SmartStudy

Temat projektu: SmartStudy – aplikacja do organizacji nauki i zarządzania zadaniami&nbsp;

Wersja dokumentu: 1.0&nbsp;

Repozytorium Git: [https\://github.com/LukaszSzachowicz/SmartStudy-PAWwP](https://github.com/LukaszSzachowicz/SmartStudy-PAWwP)

Autorzy: Łukasz Szachowicz, Kacper Kajko, Szymon Naumowicz

---

## 1\. Wybór tematu i cel projektu

Wybranym tematem jest **SmartStudy** – aplikacja webowa w architekturze klient-serwer wspomagająca studentów w organizacji nauki, planowaniu zadań, kontrolowaniu terminów oraz monitorowaniu postępów.

W trakcie semestru studenci muszą jednocześnie zarządzać wieloma przedmiotami, projektami, kolokwiami i zadaniami o różnych priorytetach. Celem aplikacji jest zebranie tych informacji w jednym miejscu. System pełni funkcję menedżera zadań i kalendarza, umożliwia mierzenie czasu nauki oraz wykorzystuje metody Data Science do analizy produktywności i wspomagania planowania.

---

## 2\. Użytkownicy systemu i ich potrzeby

### 2.1. Grupy docelowe (Persony)

1. **Student studiów dziennych (główny użytkownik)**

   - Charakterystyka: Realizuje wiele przedmiotów w semestrze, ma liczne terminy oddania laboratoriów i projektów, często uczy się nieregularnie (szczególnie przed sesją).  
   - Potrzeby: Szybki podgląd zbliżających się i zaległych terminów, grupowanie zadań według przedmiotów, śledzenie postępów oraz informacja, w jakich godzinach uczy się najefektywniej.  
2. **Student pracujący / studiów zaocznych**

   - Charakterystyka: Ma ograniczony czas wolny i musi precyzyjnie planować naukę wieczorami oraz w weekendy.  
   - Potrzeby: Ustawianie celów tygodniowych i miesięcznych, rejestrowanie czasu nauki oraz automatyczne szacowanie, ile czasu zajmie realizacja nowego zadania.  
3. **Administrator systemu (rola techniczna)**

   - Charakterystyka: Osoba dbająca o poprawność działania aplikacji, dane testowe oraz bezpieczeństwo.  
   - Potrzeby: Wygodny panel administracyjny do zarządzania kontami, podglądu rekordów w bazie danych i weryfikacji działania systemu.

### 2.2. Kluczowe potrzeby użytkowników (User Stories)

- Jako student chcę założyć konto i bezpiecznie się zalogować, aby mieć dostęp do mojego planu nauki z poziomu przeglądarki internetowej.  
- Jako student chcę tworzyć przedmioty i przypisywać do nich zadania z terminem oraz priorytetem, aby utrzymać porządek w obowiązkach.  
- Jako student chcę wyszukiwać i filtrować zadania po przedmiocie, terminie i statusie, aby szybko skupić się na tym, co najpilniejsze.  
- Jako student chcę widzieć podsumowanie zadań wykonanych, niewykonanych i przeterminowanych, aby kontrolować zaległości.  
- Jako student chcę rejestrować czas poświęcony na naukę oraz przeglądać wykresy efektywności, aby lepiej zarządzać swoim czasem.  
- Jako student chcę otrzymywać szacowany czas potrzebny na nowe zadanie na podstawie historii podobnych zadań, aby trafniej planować tydzień.

---

## 3\. Wybór funkcjonalności

### 3.1. Funkcjonalności podstawowe (MVP)

1. **Rejestracja i logowanie użytkowników** – tworzenie konta, bezpieczne hashowanie haseł, uwierzytelnianie użytkowników w API (wbudowany mechanizm Django i Django REST Framework), wylogowanie oraz podgląd profilu.  
2. **Zarządzanie przedmiotami (CRUD)** – dodawanie, przeglądanie, edycja i usuwanie przedmiotów akademickich z walidacją formularzy.  
3. **Zarządzanie zadaniami (CRUD)** – dodawanie, edycja, usuwanie i zmiana statusu zadań przypisanych do przedmiotów z walidacją danych po stronie klienta i serwera.  
4. **Atrybuty zadań** – określanie terminu realizacji, priorytetu (niski, średni, wysoki) oraz statusu (do zrobienia, w trakcie, wykonane).  
5. **Wyszukiwanie i filtrowanie zadań** – przeglądanie zadań z możliwością wyszukiwania po frazie oraz filtrowania według przedmiotu, przedziału dat i statusu.  
6. **Podsumowanie zadań** – zbiorcze zestawienie liczby zadań wykonanych, niewykonanych i przeterminowanych.

### 3.2. Funkcjonalności rozszerzone

1. **Rejestrowanie czasu nauki** – zapisywanie sesji nauki (timer lub ręczny wpis) powiązanych z przedmiotem lub konkretnym zadaniem.  
2. **Kalendarz zadań** – prezentacja zaplanowanych zadań i terminów realizacji w widoku kalendarza w przeglądarce.  
3. **Definiowanie celów** – określanie celów tygodniowych i miesięcznych (czas nauki lub liczba ukończonych zadań) oraz śledzenie postępu.  
4. **Automatyczne raporty postępów** – generowanie podsumowań aktywności za wybrany okres.  
5. **Dashboard analityczny** – wykresy (Chart.js) prezentujące aktywność, rozkład czasu na przedmioty i efektywność nauki.

### 3.3. Element Data Science

Element Data Science zostanie udostępniony jako usługa backendowa (endpointy API zwracające JSON), a uzyskane wyniki wraz z ich interpretacją będą prezentowane bezpośrednio w interfejsie aplikacji:

1. **Analiza produktywności użytkownika** – obliczanie wskaźników efektywności na podstawie czasu poświęconego na naukę oraz liczby wykonanych zadań.  
2. **Identyfikacja najlepszych dni i pór dnia** – analiza statystyczna historycznych sesji nauki wskazująca dni tygodnia i pory dnia (rano, popołudnie, wieczór), w których użytkownik osiąga najlepsze wyniki.  
3. **Automatyczne szacowanie czasu realizacji nowych zadań** – prognozowanie czasu potrzebnego na nowe zadanie na podstawie historii podobnych zadań (z uwzględnieniem przedmiotu, priorytetu i opisu zadania, np. przy użyciu biblioteki scikit-learn z prostą średnią historyczną jako rozwiązaniem awaryjnym dla małej liczby danych).

---

## 4\. Podział obowiązków w zespole

| Rola w zespole | Osoba odpowiedzialna | Zakres obowiązków |
| :---- | :---- | :---- |
| Backend i Baza Danych | Kacper Kajko | Konfiguracja projektu Django, modele bazy danych (Django ORM) i migracje, uwierzytelnianie użytkowników oraz endpointy CRUD dla przedmiotów i zadań z walidacją i obsługą błędów HTTP. |
| Backend i Data Science | Łukasz Szachowicz | Implementacja sesji nauki, celów, generowania raportów oraz usługi Data Science (analiza produktywności, najlepsze pory nauki, szacowanie czasu zadań w pandas, NumPy i scikit-learn). |
| Frontend i Wizualizacja | Szymon Naumowicz | Interfejs użytkownika w HTML, CSS i JavaScript z komunikacją przez fetch(), formularze z walidacją, widok kalendarza oraz dashboard z wykresami i prezentacją wyników Data Science w Chart.js. |
| Git, Dokumentacja API i Jakość | rola współdzielona | Zarządzanie repozytorium Git (GitHub/GitLab) i Code Review, przygotowanie dokumentacji API (Swagger UI / OpenAPI), testowanie endpointów i obsługa sytuacji nietypowych oraz prowadzenie dokumentacji projektu. |

---

## 5\. Wybór architektury, frameworka backendowego i technologii

Projekt realizowany jest w **architekturze klient-serwer**, w której przeglądarkowy frontend komunikuje się z backendem za pomocą zapytań HTTP z wymianą danych w formacie JSON.

### 5.1. Wybrany framework backendowy: Django 5 \+ Django REST Framework (Python 3.11+)

**Uzasadnienie wyboru:**

- **Szybki start i kompletność narzędzi** – Django dostarcza od razu gotowy system kont użytkowników, bezpieczne hashowanie haseł, własny ORM oraz automatyczny system migracji bazy danych.  
- **Wygodne budowanie API JSON** – rozszerzenie Django REST Framework (DRF) zapewnia gotowe mechanizmy serializacji danych do JSON, walidacji danych wejściowych, obsługi błędów ze standardowymi kodami statusu HTTP oraz wbudowane uwierzytelnianie tokenowe.  
- **Wbudowany panel administratora** – Django Admin pozwala łatwo dodawać dane testowe, przeglądać tabele i weryfikować poprawność relacji w trakcie prac nad projektem.  
- **Bezpośrednia integracja z Data Science** – wykorzystanie Pythona umożliwia uruchamianie analiz w pandas, NumPy i scikit-learn bezpośrednio w usłudze backendowej.

### 5.2. Pozostałe wybrane technologie

- **Frontend:** HTML, CSS, JavaScript z wykorzystaniem `fetch()` do komunikacji z API (bez zbędnych frameworków typu React, Angular czy Vue).  
- **Wizualizacja danych:** Chart.js (wykresy na dashboardzie oraz prezentacja wyników modułu Data Science).  
- **Baza danych:** SQLite (relacyjna baza danych wbudowana w środowisko Python/Django, niewymagająca instalacji zewnętrznego serwera).  
- **ORM i migracje:** Django ORM (wbudowane komendy `makemigrations` i `migrate`).  
- **Dokumentacja API:** Swagger UI / OpenAPI (generowana automatycznie przez `drf-spectacular` pod adresem `/api/docs/`).  
- **Analiza danych (Data Science):** pandas, NumPy, scikit-learn.  
- **Kontrola wersji i praca zespołowa:** Git oraz GitHub / GitLab.

---

## 6\. Wstępny schemat bazy danych

Poniżej przedstawiono projekt tabel relacyjnej bazy danych odwzorowanych jako modele Django ORM.

### 6.1. Opis tabel i atrybutów

**1\. Tabela: users (model User rozszerzający Django AbstractUser)** Przechowuje dane kont użytkowników systemu.

- id – klucz główny (BigAutoField)  
- email – adres e-mail do logowania (EmailField, unikalny, wymagany)  
- username – nazwa użytkownika (CharField, unikalna, wymagana)  
- password – zahashowane hasło (CharField, wymagane)  
- is\_active – czy konto jest aktywne (BooleanField, domyślnie True)  
- date\_joined – data rejestracji (DateTimeField, ustawiana automatycznie)

**2\. Tabela: subjects (model Subject)** Przechowuje przedmioty akademickie utworzone przez użytkownika.

- id – klucz główny (BigAutoField)  
- user\_id – klucz obcy do tabeli users (ForeignKey, CASCADE)  
- name – nazwa przedmiotu (CharField, max 150 znaków, wymagane)  
- description – opcjonalny opis przedmiotu (TextField, może być puste)  
- color\_hex – kolor etykiety w kalendarzu i na wykresach (CharField, domyślnie \#3B82F6)  
- semester – oznaczenie semestru, np. 2026/2027 Zima (CharField, opcjonalne)  
- created\_at – data utworzenia (DateTimeField)

**3\. Tabela: tasks (model Task)** Przechowuje zadania przypisane do użytkownika oraz wybranego przedmiotu.

- id – klucz główny (BigAutoField)  
- user\_id – klucz obcy do tabeli users (ForeignKey, CASCADE)  
- subject\_id – klucz obcy do tabeli subjects (ForeignKey, SET\_NULL, opcjonalne)  
- title – tytuł zadania (CharField, max 200 znaków, wymagane)  
- description – szczegółowy opis zadania (TextField, opcjonalne)  
- due\_date – termin wykonania zadania (DateTimeField, opcjonalne)  
- priority – priorytet: low, medium, high (CharField z choices, domyślnie medium)  
- status – status: todo, in\_progress, done (CharField z choices, domyślnie todo)  
- estimated\_minutes – szacowany czas wykonania w minutach (PositiveIntegerField, opcjonalne)  
- actual\_minutes – łączny zarejestrowany czas pracy w minutach (PositiveIntegerField, domyślnie 0\)  
- completed\_at – data faktycznego ukończenia zadania (DateTimeField, opcjonalne)  
- created\_at – data dodania (DateTimeField)  
- updated\_at – data ostatniej modyfikacji (DateTimeField)

**4\. Tabela: study\_sessions (model StudySession)** Rejestr sesji nauki będący podstawą statystyk i modułu Data Science.

- id – klucz główny (BigAutoField)  
- user\_id – klucz obcy do tabeli users (ForeignKey, CASCADE)  
- subject\_id – klucz obcy do tabeli subjects (ForeignKey, SET\_NULL, opcjonalne)  
- task\_id – klucz obcy do tabeli tasks (ForeignKey, SET\_NULL, opcjonalne)  
- start\_time – data i godzina rozpoczęcia sesji (DateTimeField, wymagane)  
- end\_time – data i godzina zakończenia sesji (DateTimeField, opcjonalne)  
- duration\_minutes – czas trwania sesji w minutach (PositiveIntegerField, wymagane)  
- focus\_rating – subiektywna ocena skupienia w skali 1–5 (PositiveSmallIntegerField, opcjonalne)  
- notes – notatki z sesji nauki (TextField, opcjonalne)

**5\. Tabela: goals (model Goal)** Cele tygodniowe i miesięczne definiowane przez studenta.

- id – klucz główny (BigAutoField)  
- user\_id – klucz obcy do tabeli users (ForeignKey, CASCADE)  
- title – nazwa celu (CharField, max 200 znaków, wymagane)  
- period\_type – rodzaj okresu: weekly lub monthly (CharField z choices, wymagane)  
- target\_minutes – docelowa liczba minut nauki (PositiveIntegerField, opcjonalne)  
- target\_tasks – docelowa liczba ukończonych zadań (PositiveIntegerField, opcjonalne)  
- start\_date – data rozpoczęcia okresu (DateField, wymagane)  
- end\_date – data zakończenia okresu (DateField, wymagane)  
- is\_achieved – status realizacji celu (BooleanField, domyślnie False)  
- created\_at – data utworzenia (DateTimeField)

**6\. Tabela: progress\_reports (model ProgressReport)** Archiwum automatycznie generowanych raportów postępów.

- id – klucz główny (BigAutoField)  
- user\_id – klucz obcy do tabeli users (ForeignKey, CASCADE)  
- period\_start – początek okresu raportu (DateField, wymagane)  
- period\_end – koniec okresu raportu (DateField, wymagane)  
- total\_study\_minutes – łączny czas nauki w okresie (PositiveIntegerField)  
- tasks\_completed – liczba zadań ukończonych w okresie (PositiveIntegerField)  
- tasks\_overdue – liczba zadań przeterminowanych (PositiveIntegerField)  
- productivity\_score – wyliczony wskaźnik produktywności (FloatField, opcjonalne)  
- summary\_payload – dodatkowe statystyki do wykresów (JSONField, opcjonalne)  
- generated\_at – data wygenerowania raportu (DateTimeField)

### 6.2. Zestawienie relacji między tabelami

- **users – subjects (relacja 1:N):** Jeden użytkownik może zdefiniować wiele przedmiotów; usunięcie konta usuwa powiązane przedmioty.  
- **users – tasks (relacja 1:N):** Jeden użytkownik zarządza wieloma zadaniami.  
- **subjects – tasks (relacja 1:N):** Do jednego przedmiotu może być przypisanych wiele zadań. Relacja jest opcjonalna – usunięcie przedmiotu ustawia subject\_id na wartość pustą (SET\_NULL), dzięki czemu historia zadania nie ginie.  
- **tasks – study\_sessions (relacja 1:N):** Jedno zadanie może być realizowane w ramach wielu sesji nauki.  
- **subjects – study\_sessions (relacja 1:N):** Sesja nauki może być przypisana do przedmiotu także bez konkretnego zadania (np. powtórka przed egzaminem).  
- **users – goals (relacja 1:N):** Każdy użytkownik określa własne cele tygodniowe i miesięczne.  
- **users – progress\_reports (relacja 1:N):** Każdy użytkownik ma dostęp do historii swoich wygenerowanych raportów.

---

## 7\. Specyfikacja podstawowych endpointów API

Wszystkie endpointy REST API są udostępniane pod prefiksem `/api/v1/` (z końcowym ukośnikiem zgodnie z konwencją Django) i przyjmują oraz zwracają dane w formacie JSON. Dodatkowo dostępne będą:

- `/admin/` – wbudowany panel administracyjny Django,  
- `/api/docs/` – interaktywna dokumentacja Swagger UI / OpenAPI.

Endpointy wymagające uwierzytelnienia korzystają z wbudowanego w DRF uwierzytelniania tokenowego (`Authorization: Token <key>`).

### 7.1. Uwierzytelnianie i profil użytkownika

| Metoda | Endpoint | Opis | Wymaga Auth | Kody statusu |
| :---- | :---- | :---- | :---- | :---- |
| POST | /api/v1/auth/register/ | Rejestracja nowego konta użytkownika | Nie | 201, 400 |
| POST | /api/v1/auth/login/ | Logowanie i pobranie tokenu dostępu | Nie | 200, 400, 401 |
| POST | /api/v1/auth/logout/ | Wylogowanie i unieważnienie tokenu | Tak | 204, 401 |
| GET | /api/v1/users/me/ | Pobranie danych zalogowanego użytkownika | Tak | 200, 401 |

### 7.2. Zarządzanie przedmiotami

| Metoda | Endpoint | Opis | Wymaga Auth | Kody statusu |
| :---- | :---- | :---- | :---- | :---- |
| GET | /api/v1/subjects/ | Pobranie listy przedmiotów użytkownika | Tak | 200 |
| POST | /api/v1/subjects/ | Dodanie nowego przedmiotu | Tak | 201, 400 |
| GET | /api/v1/subjects/{id}/ | Pobranie szczegółów wybranego przedmiotu | Tak | 200, 404 |
| PATCH | /api/v1/subjects/{id}/ | Częściowa edycja przedmiotu | Tak | 200, 400, 404 |
| DELETE | /api/v1/subjects/{id}/ | Usunięcie przedmiotu | Tak | 204, 404 |

### 7.3. Zarządzanie zadaniami

| Metoda | Endpoint | Opis | Wymaga Auth | Kody statusu |
| :---- | :---- | :---- | :---- | :---- |
| GET | /api/v1/tasks/ | Lista zadań z wyszukiwaniem i filtrowaniem (?search=\&subject=\&status=\&priority=\&due\_after=\&due\_before=\&overdue=true) | Tak | 200 |
| POST | /api/v1/tasks/ | Utworzenie nowego zadania | Tak | 201, 400 |
| GET | /api/v1/tasks/summary/ | Podsumowanie zadań: wykonane, niewykonane, przeterminowane | Tak | 200 |
| GET | /api/v1/tasks/calendar/ | Zestawienie zadań według dat do widoku kalendarza (?month=2026-12) | Tak | 200 |
| GET | /api/v1/tasks/{id}/ | Pobranie szczegółów zadania | Tak | 200, 404 |
| PATCH | /api/v1/tasks/{id}/ | Edycja zadania (zmiana statusu, terminu, priorytetu) | Tak | 200, 400, 404 |
| DELETE | /api/v1/tasks/{id}/ | Usunięcie zadania | Tak | 204, 404 |

### 7.4. Sesje nauki, cele, raporty i Data Science (Moduły rozszerzone)

| Metoda | Endpoint | Opis | Wymaga Auth | Kody statusu |
| :---- | :---- | :---- | :---- | :---- |
| GET | /api/v1/study-sessions/ | Lista sesji nauki z filtrowaniem po dacie i przedmiocie | Tak | 200 |
| POST | /api/v1/study-sessions/ | Zapisanie nowej sesji nauki | Tak | 201, 400 |
| GET | /api/v1/goals/ | Lista celów tygodniowych i miesięcznych wraz z postępem | Tak | 200 |
| POST | /api/v1/goals/ | Utworzenie nowego celu | Tak | 201, 400 |
| GET | /api/v1/analytics/dashboard/ | Dane zagregowane do wykresów Chart.js na dashboardzie | Tak | 200 |
| GET | /api/v1/analytics/productivity/ | (DS) Analiza produktywności oraz najlepszych dni i pór dnia z interpretacją | Tak | 200 |
| POST | /api/v1/analytics/estimate-time/ | (DS) Szacowanie czasu realizacji nowego zadania | Tak | 200, 400 |
| POST | /api/v1/reports/generate/ | Wygenerowanie raportu postępów za wybrany okres | Tak | 201, 400 |

### 7.5. Przykładowe formaty danych (JSON)

Przykładowe żądanie POST /api/v1/tasks/:

```json
{
  "subject": 2,
  "title": "Przygotować sprawozdanie z laboratorium 4",
  "description": "Wykonać analizę zapytań SQL i porównać indeksy B-Tree.",
  "due_date": "2026-12-20T23:59:00Z",
  "priority": "high",
  "status": "todo",
  "estimated_minutes": 120
}
```

Przykładowa odpowiedź GET /api/v1/tasks/summary/:

```json
{
  "total": 18,
  "completed": 10,
  "pending": 6,
  "overdue": 2,
  "completion_rate": 55.56
}
```

---

## 8\. Repozytorium Git i szkielet aplikacji

### 8.1. Zasady pracy z repozytorium Git

- **Strategia gałęzi:**  
  - `main` – stabilna wersja aplikacji gotowa do prezentacji.  
  - `develop` – główna gałąź integracyjna do bieżącego łączenia prac zespołu.  
  - `feature/<nazwa>` – gałęzie robocze tworzone od gałęzi develop (np. feature/auth, feature/tasks-crud, feature/ds-productivity).  
  - Zmiany scalane są przez Pull Request na GitHub/GitLab po sprawdzeniu kodu przez minimum jednego członka zespołu.  
- **Konwencja nazw commitów:**  
  - `feat:` nowa funkcjonalność  
  - `fix:` poprawka błędu  
  - `docs:` dokumentacja  
  - `refactor:` refaktoryzacja kodu  
  - `chore:` konfiguracja i porządki w repozytorium

### 8.2. Szkielet katalogów aplikacji (klient-serwer)

Projekt został podzielony na część serwerową (aplikacje Django) oraz lekką część kliencką w przeglądarce (HTML, CSS, JavaScript \+ Chart.js):

```
smartstudy/
├── backend/
│   ├── config/                     # Główna konfiguracja projektu Django
│   │   ├── __init__.py
│   │   ├── settings.py             # Ustawienia projektu (SQLite, DRF, aplikacje)
│   │   ├── urls.py                 # Główne trasy URL (/admin/, /api/v1/, /api/docs/)
│   │   ├── asgi.py
│   │   └── wsgi.py
│   ├── apps/
│   │   ├── accounts/               # Aplikacja: użytkownicy i uwierzytelnianie
│   │   │   ├── migrations/
│   │   │   ├── admin.py
│   │   │   ├── models.py           # Model User
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   └── urls.py
│   │   ├── tasks/                  # Aplikacja: przedmioty i zadania
│   │   │   ├── migrations/
│   │   │   ├── admin.py
│   │   │   ├── models.py           # Modele Subject, Task
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   └── urls.py
│   │   ├── tracker/                # Aplikacja: sesje nauki i cele
│   │   │   ├── migrations/
│   │   │   ├── admin.py
│   │   │   ├── models.py           # Modele StudySession, Goal
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   └── urls.py
│   │   └── analytics/              # Aplikacja: raporty, dashboard i Data Science
│   │       ├── migrations/
│   │       ├── admin.py
│   │       ├── models.py           # Model ProgressReport
│   │       ├── serializers.py
│   │       ├── views.py
│   │       ├── urls.py
│   │       └── services/
│   │           ├── productivity.py     # Analiza produktywności i najlepszych pór dnia
│   │           └── time_estimator.py   # Szacowanie czasu nowych zadań (scikit-learn)
│   ├── manage.py                   # Narzędzie CLI Django (runserver, migrate)
│   └── requirements.txt
├── frontend/
│   ├── index.html                  # Główny widok aplikacji w przeglądarce
│   ├── css/
│   │   └── style.css               # Style interfejsu użytkownika
│   └── js/
│       ├── api.js                  # Obsługa zapytań HTTP do backendu przez fetch()
│       ├── app.js                  # Logika widoków, formularzy, walidacji i kalendarza
│       └── charts.js               # Wizualizacja danych i wyników DS w Chart.js
├── docs/
│   └── etap1_smartstudy.md         # Dokumentacja Etapu 1
├── .gitignore
└── README.md                       # Instrukcja uruchomienia projektu
```

### 

&nbsp;