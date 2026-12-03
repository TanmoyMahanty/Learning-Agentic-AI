# GitHub Actions and CI/CD --- Study Notes

## 1. Introduction

Modern software is rarely built by one person in one sitting. Developers
make changes, collaborate through GitHub, run tests, fix bugs, and
release updates. Repeating these steps manually for every change is slow
and can lead to mistakes.

**Automation** helps make this process consistent. Instead of relying on
someone to remember every command, we can define steps that run
automatically when something happens in a repository.

GitHub Actions is GitHub's automation platform. It can automate
software-development tasks such as:

-   Installing project dependencies.
-   Building an application.
-   Running automated tests.
-   Checking code quality.
-   Publishing packages.
-   Deploying an application.
-   Managing repository tasks, such as adding labels to new issues.

A workflow can run when code is pushed, a pull request is opened, an
issue is created, or another supported event occurs.

**Main idea:** GitHub Actions lets us describe *what should happen* and
*when it should happen* using workflow files stored in the repository.

------------------------------------------------------------------------

## 2. What Are GitHub Actions and a CI/CD Pipeline?

### 2.1 Git, GitHub, and GitHub Actions

These three terms are related, but they are not the same:

  -----------------------------------------------------------------------
  Term                                Meaning
  ----------------------------------- -----------------------------------
  **Git**                             A distributed version-control
                                      system. It tracks changes to files
                                      and helps developers work with
                                      branches and commits.

  **GitHub**                          A platform for hosting Git
                                      repositories and collaborating
                                      through features such as pull
                                      requests and issues.

  **GitHub Actions**                  GitHub's automation platform. It
                                      runs workflows in response to
                                      events and can build, test, and
                                      deploy code.
  -----------------------------------------------------------------------

For example, Git tracks the changes you make to a Python file. GitHub
hosts the repository and lets another developer review your changes.
GitHub Actions can automatically run your tests when you push those
changes or open a pull request.

### 2.2 What is GitHub Actions?

**GitHub Actions** is an automation and CI/CD platform built into
GitHub. You define workflows in YAML files and store them in:

``` text
.github/workflows/
```

For example:

``` text
my-project/
├── src/
├── tests/
├── requirements.txt
└── .github/
    └── workflows/
        └── tests.yml
```

When a configured event occurs, GitHub Actions starts the workflow and
executes the jobs and steps defined in the YAML file.

### 2.3 What is CI?

**CI stands for Continuous Integration.**

Continuous Integration is the practice of frequently integrating code
changes into a shared repository and automatically checking those
changes.

A typical CI process is:

1.  A developer makes changes locally.
2.  The developer commits and pushes the changes to GitHub.
3.  GitHub Actions starts a workflow.
4.  The workflow installs dependencies and runs checks, such as unit
    tests.
5.  The team reviews the results and fixes any failures.

The purpose of CI is to find problems early, while the changes are still
small and easier to understand.

**Example:** If a developer changes a function and accidentally breaks
an existing feature, an automated test can fail as soon as the change is
pushed or a pull request is opened.

### 2.4 What is CD?

**CD can mean Continuous Delivery or Continuous Deployment.** Both
extend the automation beyond integration and testing.

-   **Continuous Delivery:** The application is automatically built and
    validated so that it is ready to release. A person may still need to
    approve or initiate the production release.
-   **Continuous Deployment:** Every change that passes the required
    checks is automatically deployed to production, without a manual
    release approval step.

A simplified delivery pipeline might look like this:

``` text
Code Change
    |
    v
Build / Prepare Application
    |
    v
Run Automated Tests
    |
    v
Quality Checks
    |
    v
Deploy to Development / Staging
    |
    v
Approval (may be required)
    |
    v
Production
```

The exact stages depend on the project. A small project may only run
tests, while a larger application may have separate development, QA,
UAT, staging, and production environments.

### 2.5 CI vs. CD

  -----------------------------------------------------------------------
  Concept                 Main purpose            Example
  ----------------------- ----------------------- -----------------------
  **CI**                  Integrate and validate  Run unit tests when a
                          code changes            pull request is opened.
                          frequently.             

  **Continuous Delivery** Keep validated code     Build the application
                          ready for release.      and prepare a
                                                  production release,
                                                  with approval before
                                                  deployment.

  **Continuous            Automatically release   Deploy to production
  Deployment**            every qualifying        after all required
                          change.                 checks pass.
  -----------------------------------------------------------------------

**Remember:** CI checks whether a change is safe to integrate. CD
automates preparing or releasing that change.

------------------------------------------------------------------------

## 3. Developer Workflow --- With Example

A developer workflow is the sequence of steps developers follow to
implement, review, test, and merge a change.

Teams commonly use branches so that new work can be developed without
directly changing the stable `main` branch.

### 3.1 Example: Adding a Login Feature

Suppose a team is building a web application. A developer is assigned a
task:

> Add a login feature to the application.

A typical workflow is:

1.  **Start from the latest main branch.**\
    The developer updates their local copy of the repository.

    ``` bash
    git switch main
    git pull origin main
    ```

2.  **Create a feature branch.**\
    The developer creates a separate branch for the task.

    ``` bash
    git switch -c feature/login
    ```

3.  **Write the code.**\
    The developer implements the login feature and adds or updates
    relevant tests.

4.  **Run tests locally.**\
    The developer checks that the changes work before sharing them.

    ``` bash
    pytest
    ```

5.  **Commit the changes.**

    ``` bash
    git add .
    git commit -m "Add login feature"
    ```

6.  **Push the feature branch to GitHub.**

    ``` bash
    git push -u origin feature/login
    ```

7.  **Open a Pull Request (PR).**\
    The developer creates a pull request from `feature/login` into
    `main`. A pull request asks the team to review and merge the
    proposed changes.

8.  **GitHub Actions runs CI checks.**\
    A workflow can automatically install dependencies and run tests when
    the pull request is opened or updated.

9.  **Review and fix issues.**\
    Teammates review the code. If a test fails or a reviewer requests a
    change, the developer updates the branch and pushes again. The
    workflow can run again.

10. **Merge the pull request.**\
    Once the required reviews and checks pass, the changes can be merged
    into `main`.

11. **Deploy the application (if configured).**\
    A separate workflow may deploy the merged code to a development,
    staging, or production environment.

### 3.2 Workflow at a Glance

``` text
main branch
    |
    | Create feature branch
    v
feature/login
    |
    | Write code + local tests
    v
Commit and Push
    |
    v
Open Pull Request
    |
    v
GitHub Actions: Build / Test / Check
    |
    +---- Failure ----> Fix code and push again
    |                         |
    |                         +----> Workflow runs again
    |
    +---- Success ----> Code Review
                              |
                              v
                         Merge into main
                              |
                              v
                       Deploy (if configured)
```

### 3.3 Why Use Feature Branches and Pull Requests?

-   **Isolation:** Work on a feature without directly changing `main`.
-   **Collaboration:** Other developers can review the proposed changes.
-   **Early feedback:** Automated checks can detect errors before
    merging.
-   **Safer integration:** Teams can require tests and approvals before
    code is merged.
-   **Traceability:** The pull request records the discussion and
    changes associated with the task.

**Important:** Opening a pull request does not automatically mean the
code will be merged or deployed. Those actions depend on repository
rules, team decisions, and workflow configuration.

------------------------------------------------------------------------

## 4. Unit Testing Workflow Implementation Using GitHub Actions

Now let's implement a basic CI workflow for a Python project using
**pytest**.

### 4.1 What is Unit Testing?

**Unit testing** means testing a small, individual part of a
program---usually a function or method---in isolation.

For example, consider a function that adds two numbers:

``` python
def add(a, b):
    return a + b
```

A unit test checks whether the function returns the expected result:

``` python
def test_add():
    assert add(2, 3) == 5
```

If the function returns an unexpected value, the test fails.

### 4.2 What is pytest?

`pytest` is a Python testing framework. It makes it easy to write and
run tests.

Install it:

``` bash
pip install pytest
```

A common convention is to place tests in a folder named `tests` and name
test files with the `test_` prefix.

Example project structure:

``` text
my-python-project/
├── app.py
├── tests/
│   └── test_app.py
├── requirements.txt
└── .github/
    └── workflows/
        └── python-tests.yml
```

### 4.3 Create the Python Application

Create `app.py`:

``` python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b
```

### 4.4 Write Unit Tests

Create `tests/test_app.py`:

``` python
from app import add, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2
```

The test functions begin with `test_`, so pytest can discover them
automatically.

Run the tests locally from the project root:

``` bash
pytest
```

If both tests pass, pytest reports that two tests passed. If an
assertion is incorrect or the application code has a bug, pytest reports
a failure.

### 4.5 Create the GitHub Actions Workflow

Inside the project, create this directory and file:

``` text
.github/workflows/python-tests.yml
```

Add the following workflow:

``` yaml
name: Python Unit Tests

on:
  push:
    branches: [main]

  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install pytest

      - name: Run unit tests
        run: pytest
```

This workflow runs when code is pushed to `main` or when a pull request
targets `main`.

> The action versions shown are illustrative pinned major versions. For
> production repositories, review and update action versions as part of
> normal maintenance.

### 4.6 Understand the YAML Workflow Line by Line

#### `name`

``` yaml
name: Python Unit Tests
```

This gives the workflow a readable name. You will see it in the
repository's **Actions** tab.

#### `on`

``` yaml
on:
  push:
    branches: [main]

  pull_request:
    branches: [main]
```

`on` defines the events that trigger the workflow.

-   `push`: Run the workflow when commits are pushed to the specified
    branch.
-   `pull_request`: Run the workflow for pull-request activity targeting
    the specified branch.
-   `branches: [main]`: Restrict these triggers to the `main` branch.

#### `jobs`

``` yaml
jobs:
  test:
```

A workflow contains one or more jobs. Here, `test` is the job
identifier. A job is a group of steps that run on a runner.

#### `runs-on`

``` yaml
runs-on: ubuntu-latest
```

This tells GitHub which runner environment should execute the job.

A **runner** is the machine or environment that runs the workflow's
jobs. `ubuntu-latest` means a GitHub-hosted Ubuntu runner using the
latest supported Ubuntu image.

#### `steps`

``` yaml
steps:
```

Steps are the individual tasks executed by the job, in order.

#### Checkout the repository

``` yaml
- name: Checkout repository
  uses: actions/checkout@v4
```

The runner starts with a clean environment. This action checks out your
repository code so later steps can access the project files.

#### Set up Python

``` yaml
- name: Set up Python
  uses: actions/setup-python@v5
  with:
    python-version: "3.12"
```

This action installs and configures the requested Python version on the
runner.

`with` supplies inputs to an action. In this example, the Python version
is `3.12`.

#### Install dependencies

``` yaml
- name: Install dependencies
  run: |
    python -m pip install --upgrade pip
    pip install pytest
```

`run` executes shell commands on the runner.

The `|` in YAML allows multiple lines to be written as one multi-line
command block.

For a real project, install the dependencies your application and tests
need. For example, if your project has a `requirements.txt` file, use:

``` yaml
- name: Install dependencies
  run: |
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    pip install pytest
```

If `pytest` is already included in your development requirements, you do
not need to install it separately.

#### Run the tests

``` yaml
- name: Run unit tests
  run: pytest
```

This executes pytest. If all tests pass, the step succeeds. If one or
more tests fail, the command exits with a non-zero status and the
step---and normally the job and workflow---are marked as failed.

### 4.7 How to Run and Check the Workflow

1.  Save the workflow file under `.github/workflows/`.
2.  Commit and push the changes to GitHub.
3.  Open the repository on GitHub.
4.  Select the **Actions** tab.
5.  Open the `Python Unit Tests` workflow run.
6.  Select the `test` job to inspect its steps and logs.

When the workflow succeeds, GitHub displays a successful run. If it
fails, open the failed step and read the logs to identify the problem.

### 4.8 What Happens When a Test Fails?

Suppose a developer changes the `add()` function incorrectly:

``` python
def add(a, b):
    return a - b
```

The test still expects:

``` python
assert add(2, 3) == 5
```

The test fails because the function returns `-1` instead of `5`.

GitHub Actions marks the workflow as failed. If the repository requires
this workflow as a status check, GitHub can prevent the pull request
from being merged until the check passes.

This is one of the main benefits of CI: problems are detected before
faulty code is integrated into the main branch.

------------------------------------------------------------------------

## 5. Important GitHub Actions Concepts --- Quick Reference

  -----------------------------------------------------------------------
  Term                                Meaning
  ----------------------------------- -----------------------------------
  **Workflow**                        An automated process defined in a
                                      YAML file.

  **Event**                           Something that triggers a workflow,
                                      such as `push` or `pull_request`.

  **Job**                             A group of steps executed on a
                                      runner.

  **Runner**                          The machine/environment that
                                      executes a job.

  **Step**                            An individual task within a job.

  **Action**                          A reusable unit of automation used
                                      in a workflow.

  **`uses`**                          Runs a reusable action.

  **`run`**                           Executes shell commands.

  **`with`**                          Supplies input parameters to an
                                      action.

  **Artifact**                        A file or collection of files
                                      produced by a workflow and uploaded
                                      for later use.

  **Secret**                          Sensitive information, such as an
                                      API key, stored securely in GitHub
                                      repository or environment settings.
  -----------------------------------------------------------------------

### Workflow, Job, Step, and Action --- Relationship

``` text
Workflow
  |
  +-- Job: test
  |     |
  |     +-- Step: Checkout repository
  |     |       +-- Action: actions/checkout
  |     |
  |     +-- Step: Set up Python
  |     |       +-- Action: actions/setup-python
  |     |
  |     +-- Step: Install dependencies
  |     |       +-- Shell commands
  |     |
  |     +-- Step: Run tests
  |             +-- Shell command: pytest
  |
  +-- Job: deploy (optional)
        |
        +-- Deployment steps
```

A workflow can contain multiple jobs. Jobs run in parallel by default,
unless dependencies are configured using `needs`. Steps within a job run
sequentially.

------------------------------------------------------------------------

## 6. Best Practices

-   **Run tests locally first:** This gives quick feedback before
    pushing code.
-   **Use pull requests:** Run CI checks before merging changes into
    important branches.
-   **Keep workflows focused:** Separate testing, building, and
    deployment when that makes the pipeline easier to maintain.
-   **Pin and maintain action versions:** Review third-party actions and
    update them regularly.
-   **Use secrets for credentials:** Never hard-code API keys,
    passwords, or tokens in workflow files.
-   **Use the correct Python version:** Keep the CI Python version
    aligned with the version supported by the project.
-   **Make tests repeatable:** Tests should not depend on a developer's
    local machine or undocumented setup.
-   **Read workflow logs:** They show which step failed and provide
    useful debugging information.
-   **Protect important branches:** Use branch protection and required
    status checks where appropriate.

------------------------------------------------------------------------

## 7. Final Summary

-   **Git** tracks changes to source code.
-   **GitHub** hosts Git repositories and supports collaboration.
-   **GitHub Actions** automates tasks in a GitHub repository using YAML
    workflow files.
-   **CI (Continuous Integration)** automatically validates code changes
    through builds, tests, and other checks.
-   **CD (Continuous Delivery/Deployment)** automates preparing or
    releasing validated code.
-   Developers commonly work on feature branches and open pull requests
    to merge changes into `main`.
-   A GitHub Actions workflow can run automatically on events such as
    `push` and `pull_request`.
-   In a Python CI workflow, a runner checks out the code, sets up
    Python, installs dependencies, and runs pytest.

**The key takeaway:** GitHub Actions turns repeatable development tasks
into automated workflows, helping teams find errors earlier and deliver
software more reliably.
