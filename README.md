# Pairing kickoff exercise

Test-drive a small function with a pair partner, using the design recipe and
driver–navigator pairing.

## Learning objectives

By the end of this exercise you should be able to:

- Pair using the **driver–navigator** roles, swapping after every passing test.
- Talk through your thinking out loud, so your pair can follow and challenge it.
- Use the **design recipe** to turn a user story into a function signature and
  examples before writing any code.
- **Test-drive** a function one acceptance criterion at a time: red, green, refactor.
- Hand over the keyboard through a shared GitHub repo: commit, push, pull.

## Setup

**Before you start (once per pair)**

1. One of you forks this repository, then clones the fork.
2. Invite your pair partner to it: *Settings → Collaborators → Add people*.
3. Your partner accepts the invite and clones the same repo, ready for their turn.

**On each machine**

```shell
cd pairing_exercise_29_09_2026
python3 -m venv venv
source venv/bin/activate
pip install pytest
pytest -xv   # this should pass
```

## Instructions

Read the user story in [`design_recipe.md`](design_recipe.md), then work
through the design recipe together:

1. **Signature**: write the function signature, with its parameter(s) and return type.
2. **Examples**: turn each acceptance criterion into an example.
3. **Test-drive**: write one failing test, make it pass, refactor.

**Swap driver and navigator after every passing test.** The driver commits and
pushes; the new driver pulls and carries on.

```shell
git add . && git commit -m "<what now passes>" && git push   # outgoing driver
git pull                                                     # incoming driver
```
