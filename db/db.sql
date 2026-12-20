CREATE TABLE users (
    id            SERIAL PRIMARY KEY,
    login         VARCHAR(50)  NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    email         VARCHAR(100) NOT NULL UNIQUE,
    role          VARCHAR(20)  NOT NULL CHECK (role IN ('customer','confectioner','admin')),
    created_at    TIMESTAMP    NOT NULL DEFAULT NOW()
);
CREATE TABLE customers (
    user_id  INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    rating   NUMERIC(3,2) DEFAULT 0,
    balance  NUMERIC(12,2) DEFAULT 0
);

CREATE TABLE confectioners (
    user_id       INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    rating        NUMERIC(3,2) DEFAULT 0,
    specialization VARCHAR(100),
    portfolio_url  VARCHAR(255),
    rate           NUMERIC(10,2)
);

CREATE TABLE flavors (
    id          SERIAL PRIMARY KEY,
    category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE CASCADE,
    group_name  VARCHAR(100) NOT NULL,
    name        VARCHAR(150) NOT NULL
);
CREATE TABLE orders (
    id              SERIAL PRIMARY KEY,
    customer_id     INTEGER NOT NULL REFERENCES users(id),
    confectioner_id INTEGER REFERENCES users(id),
    category_id     INTEGER NOT NULL REFERENCES categories(id),
    request_id      INTEGER REFERENCES requests(id),
    description     TEXT,
    budget          NUMERIC(12,2),
    status          VARCHAR(20) NOT NULL DEFAULT 'created',
    created_at      TIMESTAMP NOT NULL DEFAULT NOW()
);
CREATE TABLE categories (
    id    SERIAL PRIMARY KEY,
    code  VARCHAR(30) NOT NULL UNIQUE,
    title VARCHAR(100) NOT NULL
);