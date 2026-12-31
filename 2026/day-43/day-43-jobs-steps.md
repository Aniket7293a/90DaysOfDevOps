# Day 43 – Jobs, Steps, Environment Variables & Conditionals

## Task 1: Multi-Job Workflow

Created `.github/workflows/multi-job.yml` with three jobs:

- `build` — Prints "Building the app"
- `test` — Prints "Running tests"
- `deploy` — Prints "Deploying"

Configured the dependencies so that:
- `test` runs only after `build` succeeds.
- `deploy` runs only after `test` succeeds.

**Verify:** Checked the workflow graph in the Actions tab to confirm the dependency chain.

> Yes, the workflow graph shows the dependency chain.

[Multi-Job-Workflow](https://github.com/Aniket7293a/github-actions-practice/blob/main/.github/workflows/multi-job.yml)

![snapshot](Images/img1.png)

![snapshot](Images/img2.png)

---

## Task 2: Environment Variables

Created a new workflow using environment variables at three levels:

1. **Workflow level** — `APP_NAME: myapp`
2. **Job level** — `ENVIRONMENT: staging`
3. **Step level** — `VERSION: 1.0.0`

[Env-workflow](https://github.com/Aniket7293a/github-actions-practice/blob/main/.github/workflows/env-variable.yml)

![snapshot](Images/img3.png)

---

## Task 3: Job Outputs

1. Created a job that sets an output, such as today's date as a string.
2. Created a second job that reads the output and prints it.
3. Passed the value using `outputs:` and `needs.<job>.outputs.<name>`.

[Job-Date-Workflow](https://github.com/Aniket7293a/github-actions-practice/blob/main/.github/workflows/job_date.yml)

**Write in your notes: Why would you pass outputs between jobs?**

```text
Each job runs on its own fresh runner, so outputs are how one job shares small values
(like a version, flag, or result) with the jobs that depend on it.
```

![snapshot](Images/img4.png)

![snapshot](Images/img5.png)

![snapshot](Images/img6.png)

---

## Task 4: Conditionals

Created a workflow with the following conditions:

[Conditional-Workflow](https://github.com/Aniket7293a/github-actions-practice/blob/main/.github/workflows/conditional.yml)

**1. A step that only runs when the branch is `main`.**

**2. A step that only runs when the previous step fails.**

**3. A job that only runs on `push` events, not on pull requests.**

**4. A step with `continue-on-error: true` — What does this do?**

> It allows a step to fail without failing the entire job. The error is still logged, but the job continues running and can finish successfully.

![snapshot](Images/img7.png)

![snapshot](Images/img8.png)



---

## Task 5: Putting It Together

Created `.github/workflows/smart-pipeline.yml` with the following requirements:

1. Triggers on push to any branch.
2. Has `lint` and `test` jobs running in parallel.
3. Has a `summary` job that runs after both jobs, prints whether it is a `main` branch push or a feature branch push, and displays the commit message.

[Smart-Pipeline-Workflow](https://github.com/Aniket7293a/github-actions-practice/blob/main/.github/workflows/smart-pipeline.yml)

### Lint and Test Job

![snapshot](Images/img9.png)

### Summary Job

![snapshot](Images/img10.png)

---

## Key Takeaway

### `needs:` and `outputs:` in my own words

### `needs:`

`needs:` tells a job to wait for other jobs before it starts. Without it, every job in a workflow starts at the same time, each on its own machine. With it, we can control the execution order.

```yaml
summary:
  needs: [lint, test]
```

Here, `summary` waits until both `lint` and `test` finish. By default, it only runs if both jobs succeed.

It also provides another ability: a job can only access another job's outputs if it lists that job in `needs:`.

### `outputs:`

`outputs:` is used to pass a small piece of data from one job to other jobs. Every job runs on a separate fresh machine, so a value created in one job does not automatically exist in another. `outputs:` makes that value available to dependent jobs.

```yaml
set-date:
  outputs:
    today: ${{ steps.get_date.outputs.today }}
```

This means: expose a job output named `today`, whose value comes from the step with `id: get_date`.

The step itself writes the value using:

```bash
echo "today=..." >> "$GITHUB_OUTPUT"
```
