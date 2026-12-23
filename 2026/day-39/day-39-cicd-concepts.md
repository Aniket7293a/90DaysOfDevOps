# Day 39 – What is CI/CD?

After learning YAML on Day 38, today I moved on to the basics of CI/CD. The main goal was to understand why we need automation and how code moves from a developer's machine to a server through a pipeline.

---

## Task 1: The Problem with Manual Deployments

Imagine a team of 5 developers working on the same repository and deploying their changes manually.

### 1. What can go wrong?

- Developers may face merge conflicts while working on the same files.
- Someone might deploy code without running the required tests.
- Multiple developers could deploy different versions at the same time.
- Missing deployment records can make debugging and rollbacks difficult.
- Manual configuration can introduce human errors.

### 2. What does "it works on my machine" mean?

It means an application works on a developer's local machine but fails in another environment.

This can happen because of different software versions, missing dependencies, environment variables or configuration differences.

Using Docker and a consistent CI/CD pipeline helps reduce these issues by providing a repeatable environment and automated checks.

### 3. How many times a day can a team safely deploy manually?

There is no fixed number. It depends on the application, testing process and deployment complexity.

Manual deployments are usually slower because every release requires someone to run checks, deploy the application and verify that everything is working.

---

## Task 2: CI vs CD

### Continuous Integration (CI)

CI is the practice of frequently integrating code changes into a shared repository and automatically running builds and tests.

It helps detect errors early instead of finding them during deployment.

**Example:** A developer opens a pull request, and GitHub Actions automatically runs the tests. If a required test fails, merging can be blocked until it is fixed.

### Continuous Delivery (CD)

Continuous Delivery extends CI by automatically preparing tested code for release. The application stays ready for deployment, but releasing it to production requires a manual decision.

**Example:** An application is built and deployed to staging automatically, but production deployment requires approval.

### Continuous Deployment (CD)

Continuous Deployment takes automation one step further. Every change that passes the required checks is automatically released to production without manual approval.

**Example:** A developer merges a fix into the main branch, the pipeline passes, and the updated application goes live automatically.

### Difference between CI, Continuous Delivery and Continuous Deployment

| Practice | Main purpose | Production release |
| --- | --- | --- |
| Continuous Integration | Build and test code frequently | Not required |
| Continuous Delivery | Keep tested code ready for release | Manual decision |
| Continuous Deployment | Automatically release validated changes | Automatic |

---

## Task 3: Pipeline Anatomy

A CI/CD pipeline is a series of automated tasks that help move code from development to deployment.

| Component | What it does |
| --- | --- |
| Trigger | An event that starts the pipeline, such as a push, pull request or manual trigger. |
| Stage | A logical phase of the pipeline, such as Build, Test or Deploy. |
| Job | A group of related steps performed on a runner. |
| Step | An individual command or action inside a job. |
| Runner | The machine or environment where a job executes. |
| Artifact | An output produced during the pipeline, such as a compiled application or test report, that can be stored or used later. |

In GitHub Actions, jobs can run in parallel or depend on each other using `needs`.

---

## Task 4: Draw a CI/CD Pipeline

**Scenario:** A developer pushes code to GitHub. The application is tested, built into a Docker image and deployed to a staging server.

```mermaid
flowchart TD
    A[Developer pushes code] --> B[GitHub Repository]
    B --> C[Run automated tests]
    C -->|Tests pass| D[Build Docker image]
    C -->|Tests fail| X[Stop pipeline]
    D -->|Build succeeds| E[Push image to registry]
    D -->|Build fails| X
    E --> F[Deploy to staging server]
    F --> G[Verify application]
```

Optional: Add your own pipeline diagram using ![CI/CD Pipeline](Images/img.png) 

### Workflow Explanation

1. **Trigger:** A developer pushes code to the GitHub repository.
2. **Test:** The pipeline runs automated tests to check the application.
3. **Build:** If the tests pass, the application is packaged into a Docker image.
4. **Push:** The image is uploaded to a container registry.
5. **Deploy:** The staging server pulls and runs the new image.
6. **Verify:** The deployed application is checked to confirm it is working.

If a required test or build fails, the dependent deployment job should not run.

---

## Task 5: Explore CI/CD in a Real Open-Source Project

**Repository:** [Kubernetes Minikube](https://github.com/kubernetes/minikube)

**Workflow:** [build.yml](https://github.com/kubernetes/minikube/blob/master/.github/workflows/build.yml)

**Example run:** [Minikube GitHub Actions build](https://github.com/kubernetes/minikube/actions/runs/22196201484)

### What triggers the workflow?

The example run was triggered by a push to the `master` branch.

Minikube build workflow also supports manual execution using `workflow_dispatch` and path filters for relevant changes, such as Go files, `go.mod` and the `Makefile`.

### How many jobs are shown in the example run?

The linked run shows 3 jobs:

- `build_minikube` – Builds Minikube binaries.
- `lint` – Checks code quality and style.
- `unit_test` – Runs unit tests.

The run also produced an artifact named `minikube_binaries`.

### What I learned from this workflow

- A real CI pipeline can build, lint and test an application within one workflow.
- Path filters help avoid unnecessary workflow runs.
- Jobs can run at the same time when they do not depend on each other.
- Artifacts allow build outputs to be saved for later use.

---

## Key Takeaway

CI/CD is not just about deploying an application automatically. It is about making the entire process of building, testing and releasing software more consistent, reliable and repeatable.

After learning Docker and YAML, I now have a better understanding of how these concepts fit together in a CI/CD pipeline. The next step is to implement these workflows using GitHub Actions.

---

## References

- [Understanding GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [GitHub Actions workflow artifacts](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts)
- [Minikube build workflow version comparison](https://fossies.org/diffs/minikube/1.38.1_vs_1.39.0/.github/workflows/build.yml-diff.html)
