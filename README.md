# Git Bisect: Finding the Commit That Broke Your Code

A practical demonstration of Git Bisect using a Python application with an intentionally introduced regression.

Note: This readme was modified, there was supposed to be another readme too but I had git init inside the folder so i ended up using this readme as guide, the other was just part of the simulation of shop app.

## The problem

Our application calculates the total price of a list of items. However, a change to the logging helper accidentally modifies the original list, causing the calculation to return an incorrect result.

The objective is to identify which commit introduced the regression without manually inspecting every commit.

## Repository structure

```text
bisect-example/
├── calc.py
├── helper.py
├── test_bisect.py
└── README.md
```

## Commit history

The repository contains several commits, including one that deliberately introduces a bug.

```mermaid
flowchart TD
    A["1afcdcd - Last Good Commit"] --> B["b7847dc - Bug Introduced"]
    B --> C["ba0a63f - Format Currency"]
    C --> D["bbc82b5 - Helper Method"]
    D --> E["ec3299d - Current Version"]

    classDef good fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef bad fill:#fee2e2,stroke:#dc2626,color:#991b1b
    classDef culprit fill:#fef3c7,stroke:#d97706,color:#78350f

    class A good
    class B culprit
    class C,D,E bad
```

## Run the application

```bash
python calc.py
```

## Run the regression test

```bash
python test_bisect.py
```

The test should fail in the current version.

## Investigate using Git Bisect

Start a bisect session:

```bash
git bisect start
git bisect bad ec3299d
git bisect good 1afcdcd
```

Run the regression test against each selected commit:

```bash
python test_bisect.py
```

Mark the selected commit:

```bash
git bisect good
```

Or:

```bash
git bisect bad
```

Continue until Git identifies the first bad commit.


```

## Expected result

The first bad commit should be:

```text
b7847dc - tidy up the logging
```

Inspect the changes:

```bash
git show b7847dc
```

The regression was introduced by:

```python
items.clear()
```

## Git Bisecting Screenshots

## Key takeaway

Git Bisect uses binary search to narrow down the commit history and identify the first commit that introduced a regression.

Instead of manually inspecting every change, we can systematically eliminate commits that are not responsible for the issue.

**Explore the commit history, reproduce the bug, and try Git Bisect yourself!**









```mermaid
flowchart TD
    A["1afcdcd<br/>Last known GOOD commit"] --> B["b7847dc<br/>Logging changes"]
    B --> C["ba0a63f<br/>Format currency"]
    C --> D["bbc82b5<br/>Use helper method"]
    D --> E["ec3299d<br/>Current BAD commit"]

    A:::good
    B:::culprit
    C:::bad
    D:::bad
    E:::bad

    classDef good fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef bad fill:#fee2e2,stroke:#dc2626,color:#991b1b
    classDef culprit fill:#fef3c7,stroke:#d97706,color:#78350f
```
