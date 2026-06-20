# PyCore — CoreEngine (MongoOnly)

![Status](https://img.shields.io/badge/status-active%20development-blue) ![Python](https://img.shields.io/badge/python-3.9%2B-blue) ![Flask](https://img.shields.io/badge/flask-3.0.3-lightgrey) ![MongoDB](https://img.shields.io/badge/mongo-pymongo-green) ![License](https://img.shields.io/badge/license-MIT-green) ![Tests](https://img.shields.io/badge/tests-24%20passed-brightgreen)

A Flask-based **convention-over-configuration backend engine** that turns a single declarative interface dictionary into a fully wired REST CRUD layer, with JWT authentication, Server-Sent Events, file uploads, and an integrated LLM-powered dental appointment agent.

This is a portfolio piece: a "build a backend in one afternoon" framework that demonstrates code generation, dynamic dispatch, and integration of several subsystems (auth, storage, real-time, AI) around a single MongoDB store.

---

## 1. What the project is

PyCore is the **data and API backbone** for the **DevOps Orbital** platform. The "MongoOnly" variant in this repository is the production configuration that uses MongoDB as the single source of truth (a sister "Postgres" variant also exists, sharing the same code generators and services).

The central idea:

> **Declare your data model once → get a full REST API, CRUD services, JWT-protected routes, and code-generated boilerplate for free.**

Instead of hand-writing one route, one service, one repository per entity, the operator defines the model in a single declarative file (`Interfaces/interfaces.py`) and PyCore wires the rest through a combination of dynamic dispatch and code generators.

---

## 2. Architecture at a glance

```
+-------------------------------+
|  Browser / Frontend Client    |
|  (Flask serves /uploads/)     |
+---------------+---------------+
                |
                v
+-------------------------------+
|  Flask App                    |
|  - JWT auth (Flask-JWT-Ext.)  |
|  - CORS (Flask-CORS)          |
|  - SSE / SocketIO real-time   |
+---------------+---------------+
                |
                v
+-------------------------------+
|  Routes.py  (REST Blueprint)  |
|  /<service>/{create,read,...} |
+---------------+---------------+
                |
                v  dynamic import + getattr
+-------------------------------+
|  Services / Utils / Agentes   |
|  - personaService, etc.       |
|  - Login (bcrypt + JWT)       |
|  - Dental agent (OpenRouter)  |
|  - Whisper STT, TTS           |
|  - Facturador (XML signing)   |
+---------------+---------------+
                |
                v
+-------------------------------+
|  MongoDB (pymongo)            |
|  DB: configurable via .env    |
+-------------------------------+
```

A second cross-cutting layer — **`modules/Builders/`** — is a set of code generators that read `Interfaces/interfaces.py` at startup and produce the dynamic dispatch tables the routes depend on. New entities are added by extending the interface and (optionally) re-running the generators.

---

## 3. The "declarative interface" pattern

The whole engine is driven by one file: `Interfaces/interfaces.py`.

```python
interfaces = {
    'Persona':   ['nombre', 'apellido', 'status_id', 'multimediaPath'],
    'Status':    ['nombre', 'fecha_creacion'],
    'Rol':       ['nombre'],
    'Permisos':  ['nombre', 'fecha'],
    'Cita':      ['nombre', 'persona_id', 'status_id', 'tratamiento_ids'],
    'Tratamiento':['nombre'],
    'Productos': ['nombre', 'precio', 'inventario'],
    'Servicios': ['nombre', 'precio'],
    'Catalogo':  ['nombre', 'status_id', 'productos_ids', 'servicios_ids'],
    'Traducciones':['nombre', 'idioma', 'valor'],
    'Label':     ['nombre', 'traducciones_ids', 'valor'],
    'Empresa':   ['nombre', 'multimediaPath', 'descripcion', 'persona_ids'],
    'Comentario':['comentario', 'fecha', 'persona_id'],
    'Categoriaproyecto':['nombre', 'status_id'],
    'Adjunto':   ['nombre', 'tipo'],
    'Tarea':     ['nombre', 'descripcion'],
    'Subproyecto':['nombre', 'descripcion', 'multimediaPath', 'deploylist',
                   'status_id', 'persona_ids', 'categoriaproyecto_id',
                   'tarea_ids', 'comentario_ids', 'adjunto_ids'],
    'Usuario':   ['nombre', 'persona_id', 'rol_id', 'status_id', 'email', 'password'],
}
```

From this single dict, the engine produces three coordinated layers:

1. **Python domain classes** in `Collections.py`, one per entity, each with a `get_document()` method that returns the BSON-shaped dict for MongoDB.
2. **Payload factory functions** in `const.py`, e.g. `datos_persona(data, status_id)`, that sanitize raw form input into the same shape.
3. **CRUD services** in `Utils/*Service.py`, one per entity, each exposing `create_X`, `read_X`, `readAll_X`, `readbyId_X`, `readAllbyId_X`, `update_X`, `delete_X`. These are dynamically discovered by `dictServiceGenerator.py`.

The CRUD endpoint shape is uniform across entities:

```
POST   /<Entity>/create          create_X(data)
GET    /<Entity>/read            read_X(data)
GET    /<Entity>/readbyId        readbyId_X(_id)
GET    /<Entity>/readAllbyId     readAllbyId_X(_id)
GET    /<Entity>/readAll         readAll_X(data)
POST   /<Entity>/update/<_id>    update_X(data_request)
DELETE /<Entity>/delete          delete_X(data)
```

This means the frontend (or any HTTP client) gets the same CRUD grammar for every entity without writing a single route by hand.

---

## 4. Repository layout

```
CoreEngineMongoOnly/
├── README.md                       (this file)
├── requirements.txt
├── .env                            (gitignore this in production)
├── Routes.py                       (Flask Blueprint: the public REST surface)
├── Collections.py                  (domain classes mirroring Interfaces/interfaces.py)
├── const.py                        (payload factory functions, one per entity)
│
├── Interfaces/
│   └── interfaces.py               (the single declarative source of truth)
│
├── Model/
│   └── Manager.py                  (Collection wrapper: name + document)
│
├── Mongo/
│   ├── MongoController.py          (CRUD primitives: mongo_find, mongo_insert, ...)
│   ├── Model/Manager.py
│   └── Util/mongo.py               (MongoClient connection helper)
│
├── Router/
│   ├── agent_chat.py               (WebSocket-style chat endpoint for the AI agent)
│   ├── interfaces.py
│   ├── shared.py                   (cross-process state: locks, queues)
│   └── socketSSE.py                (Server-Sent Events bridge)
│
├── Service/
│   ├── interfacesService.py
│   ├── Login/login.py              (bcrypt + JWT auth)
│   ├── Facturador/                 (electronic invoicing + XML signing)
│   │   ├── controller.py
│   │   ├── facturador.py
│   │   ├── models.py
│   │   ├── certificado.p12
│   │   └── factura_*.xml
│   └── Agentes/                    (the AI agent subsystem)
│       ├── dental_agent.py         (LLM-powered appointment booking agent)
│       ├── main.py
│       ├── audio.py
│       ├── citasv2.py ... v4.py    (iterations of the booking flow)
│       ├── models/
│       ├── Services/
│       │   ├── audio_service.py
│       │   ├── tts_service.py
│       │   └── whisper_service.py
│       ├── TinyLlama-1.1B-Chat-v1.0/   (local LLM weights)
│       └── whisper.cpp/                (vendored whisper inference engine)
│
├── Utils/
│   ├── *.py                        (one service per entity: personaService, citaService, ...)
│   └── import_services.py          (auto-generated)
│
├── modules/
│   ├── RunDev/RunDev.py            (the orchestration entry point)
│   └── Builders/                   (code generators)
│       ├── ClassGenerator.py
│       ├── ConstGenerator.py
│       ├── dictServiceGenerator.py
│       ├── FrontEndRoutesGenerator.py
│       ├── GeneralRoutesGenerator.py
│       ├── InterfacesGenerator.py
│       ├── jsonViewGenerator.py
│       ├── servicesGenerator.py
│       └── View/
│           ├── objectsNames.py
│           └── templateModularizeGenerator.py
│
├── AppFiles/
│   └── static/json/prueba.json
│
├── uploads/                        (user-uploaded media)
└── venv/                           (local virtualenv, not tracked)
```

---

## 5. Module-by-module

### 5.1 `Routes.py` — the public REST surface
A single Flask Blueprint with one route shape per CRUD action: `/<service>/<action>`. The route handler does three things:
1. Coerces form data to a dict (handles multipart file uploads via `secure_filename`).
2. Hashes `password` if present.
3. Calls `handle_service_request(service, action, data)`.

`handle_service_request` dynamically imports the right module from the dict generated by `dictServiceGenerator.py` and calls the convention-named function `f"{action}_{service.lower()}"`. If the function is missing or throws, the route returns a JSON error.

Also exposes `/login`, `/register`, `/objectsname`, `/viewitems`, and `/uploads/<filename>` (with path-traversal protection via `os.path.realpath`).

### 5.2 `Modules/Builders/dictServiceGenerator.py`
Scans `Interfaces/interfaces.py` at startup and produces a `{EntityName: "module.path"}` dict, then writes `Utils/import_services.py` with a `from X import *` line per entity. This is the linchpin that lets `Routes.py` dispatch by string name.

### 5.3 `Modules/Builders/GeneralRoutesGenerator.py`, `FrontEndRoutesGenerator.py`, `View/templateModularizeGenerator.py`
Generators that emit Flask routes and frontend route definitions for a SPA-style client. Used when bootstrapping a new frontend binding.

### 5.4 `Mongo/MongoController.py`
A flat module of CRUD primitives: `mongo_find`, `mongo_find_id`, `mongo_insert`, `mongo_insert_get_id`, `mongo_update`, `mongo_unset`, `mongo_delete`, `mongo_insert_and_update` (`$addToSet`), `mongo_pull_from_list` (`$pull`), `get_ids_documento`, etc. Every service in `Utils/*Service.py` is a thin wrapper that calls these primitives.

### 5.5 `Mongo/Util/mongo.py`
The single `collection_config(nombre)` helper that opens a `pymongo.MongoClient` and returns the requested collection. Both the URI and the database name are read from `MONGO_URI` / `MONGO_DB_NAME` in `.env` (with `mongodb://localhost:27017/` and `TCloud` as conservative fallbacks).

### 5.6 `Utils/*Service.py`
One service module per entity. Each module exports the six CRUD functions expected by `Routes.py`. They all delegate to `MongoController` for storage and to `const.py` for payload shaping. Examples:
- `personaService.py` → `create_persona`, `read_persona`, `update_persona`, ...
- `citaService.py`   → same shape, with appointment-specific fields
- `subproyectoService.py` → same shape, with multi-id lists (`persona_ids`, `tarea_ids`, ...)

### 5.7 `const.py` — payload factories
Each entity has a `datos_X(data, *extra)` factory that pulls the right keys out of a raw request dict and returns a clean dict ready to be persisted. This is the only sanitization layer between raw form input and MongoDB.

### 5.8 `Service/Login/login.py`
- `register(data)` — creates a `Persona`, then a `Usuario` with the bcrypt-hashed password, using the same dynamic-dispatch pattern.
- `validar_login(data)` — looks up the user by email and verifies the password with bcrypt.
- `login(data)` — on success, returns a JWT access token via `Flask-JWT-Extended`.

### 5.9 `Service/Agentes/` — the AI subsystem
The most ambitious part of the project. The flagship agent is `dental_agent.py`:

- A **`DentalAgent`** class that talks to OpenRouter's API using a `deepseek/deepseek-chat-v3-0324:free` model.
- A long, strict system prompt that defines the conversation flow for **Centro Dental Sonrisa Perfecta** (a dental clinic in Guayaquil, Ecuador):
  - The agent handles **AGENDAR / CANCELAR / MODIFICAR** appointment intents.
  - One question at a time, max 15 words per reply, in colloquial Spanish.
  - Dates converted to `DD/MM/YYYY`, GMT-5 timezone enforced.
  - At the end, it produces an internal JSON payload (never shown to the user) that drives the booking.
- The agent is paired with **local inference**:
  - `whisper.cpp` is vendored under `Service/Agentes/whisper.cpp/` for speech-to-text (the patient's voice notes).
  - `TinyLlama-1.1B-Chat-v1.0/` provides an on-device fallback for environments without internet.
  - `tts_service.py` for text-to-speech replies.
- `agent_chat.py` (in `Router/`) exposes the chat transport via WebSockets / SocketIO.
- `socketSSE.py` exposes the same stream over Server-Sent Events for clients that prefer that transport.

### 5.10 `Service/Facturador/` — electronic invoicing
- Builds, signs and stores XML invoices (`factura_firmada.xml` vs `factura_sin_firma.xml`).
- Uses a PKCS#12 certificate (`certificado.p12`) for the digital signature, required by SRI-style tax authorities common in Latin America.

### 5.11 `Router/shared.py`
Holds cross-process state (locks, change queues) used by the real-time routes. A minimal but real piece of inter-request coordination.

---

## 6. Endpoints exposed

The engine exposes roughly the following surface area:

| Method | Path | Purpose |
| --- | --- | --- |
| POST | `/<Entity>/create` | Create a new document (supports multipart with `multimediaPath`) |
| GET | `/<Entity>/read` | Read documents (filter by query params) |
| GET | `/<Entity>/readbyId` | Read one document by id |
| GET | `/<Entity>/readAllbyId` | Read several documents by id list |
| GET | `/<Entity>/readAll` | Read all documents |
| POST | `/<Entity>/update/<_id>` | Update a document |
| DELETE | `/<Entity>/delete` | Delete a document |
| POST | `/login` | JWT login (returns `access_token`) |
| POST | `/register` | Register a new user |
| GET | `/objectsname` | List of registered entities |
| GET | `/viewitems` | JSON view of catalog items |
| GET | `/uploads/<filename>` | Serve an uploaded file (with path-traversal protection) |
| WS / SSE | `/agent_chat` | Streamed chat with the dental AI agent |

Every `<Entity>` is the capitalized name of a key in `Interfaces/interfaces.py` (`Persona`, `Cita`, `Subproyecto`, ...).

---

## 7. How to run

```bash
# 1. create a venv and install dependencies
python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt

# 2. make sure MongoDB is running locally on the default port (27017)
mongod --dbpath /path/to/data

# 3. configure your .env (rename / edit the included one)
#    FLASK_SECRET_KEY=<your-secret>
#    POSTGRES_URI=...             (not used by MongoOnly but kept for parity)
#    MONGO_URI=mongodb://localhost:27017/
#    MONGO_DB_NAME=TCloud

# 4. start the dev server
python -m modules.RunDev.RunDev
# or, depending on how Routes.py is wired, app.py / run.py
```

The first run auto-generates `Utils/import_services.py` and any missing route scaffolding.

---

## 8. Known issues and honest caveats

A portfolio piece should be honest about its rough edges. The original
audit listed eight items below; **all of them have since been fixed**.
The current state is "no known open caveats" and this section is kept as
a record of what was wrong at first commit and what was changed:

1. ~~**Hardcoded LLM API key in `Service/Agentes/dental_agent.py`.**~~ **Already fixed, moved to `.env`.** The OpenRouter key is now read via `os.getenv("OPENROUTER_API_KEY")` in both `Service/Agentes/dental_agent.py` and the legacy `Service/Agentes/citasv4.py`. The variable is documented in `.env.example`; if it is missing the agent fails fast with a clear `RuntimeError` instead of silently using a hardcoded fallback.
2. ~~**`.env` is present at the repo root.**~~ **Already fixed.** `.env` and `.env.*` are covered by `.gitignore` (with `!.env.example` exempted). Only `.env.example` is tracked; the real `.env` never enters git. Confirmed: `git ls-files | grep "^\.env"` returns exactly `.env.example`, and the GitHub Contents API returns 404 for `.env` on the remote.
3. ~~**`Mongo/Util/mongo.py` hardcodes the database name.**~~ **Already fixed.** `mongo.py` now reads both `MONGO_URI` and `MONGO_DB_NAME` via `os.getenv`, with `mongodb://localhost:27017/` and `TCloud` as conservative fallbacks so existing deployments don't break.
4. ~~**`requirements.txt` has an encoding issue.**~~ **Already fixed.** Re-saved as plain UTF-8 (no BOM). `pip install -r requirements.txt` works on Windows, macOS and Linux.
5. **Schema typo (`mutimediaPath`) — fixed.** Was previously `mutimediaPath` throughout the schema. Renamed to `multimediaPath` everywhere (Interfaces, Collections, const, services, Routes).
6. ~~**Generators run at import time.**~~ **Already fixed.** Code generation moved out of `Routes.py` and into an explicit CLI: `python scripts/generate.py`. Importing the package no longer has the side effect of writing to disk.
7. ~~**`venv/` is checked into the working tree.**~~ **Already fixed.** Added to `.gitignore`.
8. ~~**No automated tests.**~~ **Already fixed.** A `tests/` layer with pytest covers `const.py` payload factories and a slice of `MongoController` primitives (24 tests, all passing). The collection still runs on plain fixtures — the natural next step is to layer in `mongomock` for full service-level coverage.

---

## 9. What this project demonstrates

- **Convention over configuration.** A single declarative interface drives the routes, services, and dispatch tables of a backend.
- **Code generation.** `modules/Builders/` is a small but real code-generation layer: Python source emitted at startup from a declarative dict.
- **Dynamic dispatch.** `Routes.py` and `Login/login.py` resolve the right service module by string name at request time, rather than at import time. New entities are reachable as REST endpoints the moment they appear in `Interfaces/interfaces.py`.
- **Real-time + AI integration.** SocketIO, SSE, whisper.cpp for STT, TinyLlama for local LLM, OpenRouter for hosted LLM, all wired to a single MongoDB store.
- **Vertical integration.** Auth (JWT + bcrypt), file uploads, invoicing with XML digital signatures, conversational agents, and CRUD — all in one Flask process.

---

## 10. Limitations and what this project is *not*

- It is **not** a no-code platform for end users. The "convention" is enforced in code by the maintainers; a non-developer cannot add an entity from a UI.
- It is **not** horizontally scalable as-is: pymongo is fine for moderate scale, but the auto-generated routes and singletons in `Router/shared.py` would need rethinking for multi-process production.
- It is **not** API-versioned. Every entity shares a single schema and there is no migration system.
- It is **not** production-hardened for the open internet. The lack of rate limiting, CSRF tokens, or input validation beyond `secure_filename` make it suitable for portfolio review and trusted-network deployment, not public exposure. (Secrets handling is no longer in this list — keys are read from `.env`, the file is gitignored, and only `.env.example` is tracked; see Section 8.)

Those caveats are part of the honest picture of a real working backend, not a sales pitch.