# 🔥 Initial a Odoo 18 application with Docker 🔥
## Step 1: Install docker:
Link: https://docs.docker.com/engine/install/

## Step 2: Run a postgres database:
- Run docker compose up -d then create a user for your project, example below:

## Step 3: Set up configs:
- Create folder config and it will contain odoo.conf
```
    mkdir config
    touch odoo.conf
```

- Copy file .env.example -> .env and then input variables
```
    cp .env.example .env
```

## Step 4: Run application:
```
    docker compose up -d
```

```
    # Easier if you are using Linux
    ./restart.sh
```

Test server running on https://vvt-test.dayoneteams.com/
