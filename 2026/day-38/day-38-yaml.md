# Day 38 – YAML Basics

Today, I learned the basics of YAML and practiced creating YAML files using key-value pairs, lists, nested objects, and multi-line strings.

---

## Task 1: Key-Value Pairs

Created a `person.yaml` file with some basic information about myself.

```yaml
name: Aniket
role: Devops_engineer
experience_years: 0
learning: true
```

Here, `name` and `role` are strings, `experience_years` is a number, and `learning` is a boolean.

[Person.yml](YAML_files/person.yaml)
---

## Task 2: Lists

Added the tools I’m learning and my hobbies to `person.yaml`.

```yaml
# Block style
tools:
    - linux
    - Networking
    - git & github
    - docker
    - github actions

# Flow style
hobbies: [watch movies, GYM, coding]
```

There are two ways to write a list in YAML:

1. **Block style:** Each item is written on a new line using `-`.
2. **Flow style:** Items are written inside `[]` and separated by commas.

---

## Task 3: Nested Objects

Created a `servers.yaml` file with server and database details.

```yaml
server:
  name: web
  ip: 127.168.0.10
  port: 4173

database:
  host: postgreSql
  name: app_db
  credentails:
      user: root
      password: admin123
```

In this file, the server details are nested under `server`, and the database credentials are nested inside `database`.

[Server.yml](YAML_files/Server.yaml)

> Note: I used `credentails` as the key in my file. The correct spelling is `credentials`. Also, the password shown here is only an example for practice.

YAML uses spaces for indentation. Using a tab for indentation can make the file invalid.

---

## Task 4: Multi-Line Strings

Added multi-line strings to `servers.yaml` using `|` and `>`.

### Using `|`

```yaml
startup_script: |
  echo "starting script"
  cd /app
  ./run.sh
```

The `|` symbol keeps the line breaks. It is useful when writing scripts or commands.

### Using `>`

```yaml
message: >
    hello
    welcome to Devops
    Learning YAML
```

The `>` symbol combines the lines into one line, separated by spaces.

```text
hello welcome to Devops Learning YAML
```

It is useful for writing long descriptions or paragraphs.

---

## Task 5: Validate YAML

To check YAML files, we can use `yamllint`.

Install it using:

```bash
pip install yamllint
```

Validate both files:

```bash
yamllint person.yaml servers.yaml
```

This can help find syntax errors and formatting warnings, such as incorrect indentation.

---
Validation:

[Person.yml](YAML_files/person.yaml)

![snapshot](Images/img1.png)

[Server.yml](YAML_files/server.yaml)

![snapshot](Images/img2.png)

Breaking the Indentation:

![snapshot](Images/img3.png)

---

## Task 6: Spot the Difference

### Block 1

```yaml
name: devops
tools:
  - docker
  - kubernetes
```

Both items have the same indentation, so this creates a list with two tools.

### Block 2

```yaml
name: devops
tools:
- docker
  - kubernetes
```

The indentation is different here. Instead of creating two list items, the parser can read this as one item: `docker - kubernetes`.

---

## Key Takeaways

- YAML uses key-value pairs to store data.
- Lists can be written in block style or flow style.
- Indentation is important for nesting in YAML.
- Use spaces instead of tabs for indentation.
- `|` keeps line breaks, while `>` combines lines.
- `yamllint` can help check YAML files for errors and formatting issues.
