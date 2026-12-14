# Development and recovery

## Local setup

Use Git, [uv](https://docs.astral.sh/uv/) and CPython 3.12. The project workstation runs Linux Mint with CPython 3.12.3 at `/usr/bin/python3.12`. From the repository root, run the setup script and then the diagnostics.

```bash
bash scripts/setup.sh
.venv/bin/python -m lowrider4 doctor
.venv/bin/python -m lowrider4 status
```

The dependency lock is `uv.lock`. For an existing checkout, `uv sync --locked --python /usr/bin/python3.12` synchronises the project environment without updating the lock. Review an intentional dependency change and its lock update together. [uv locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/).

Open the repository root in PyCharm. Set the project interpreter to the existing `.venv/bin/python` and use the shared configurations under `.run/`. Check the working directory and interpreter before running a configuration from a linked checkout. Personal IDE state and the virtual environment can be recreated locally.

## FreeCAD host

The workstation has FreeCAD 1.1.4, revision 45039, through Flatpak. A FreeCADCmd console probe reported OCCT 7.8.1 and bundled CPython 3.13.16. This matches the BR-Wagons host profile.

| Flatpak reference | Inspected commit |
| --- | --- |
| `org.freecad.FreeCAD/x86_64/stable` | `b7e0947f142c4e263d2cf950a7decb5a96f7243b0bf5adc9fda60d8e8d1eb811` |
| `org.kde.Platform/x86_64/6.11` | `2c059c881e5059ea801dc963cc970b83d775de03b98e9f570b31790e1f92ab5d` |

```bash
flatpak run --command=FreeCADCmd org.freecad.FreeCAD --version
flatpak info --show-commit org.freecad.FreeCAD
flatpak info --show-commit org.kde.Platform//6.11
```

Run native probes in the FreeCAD host against disposable inputs. Keep FreeCAD libraries and its bundled Python outside the project virtual environment. Record the actual FreeCAD, OCCT, Python and application identities when producing native CAD or CAM evidence. Bootstrap CI uses the project environment for offline checks.

## Regression and review

Run these commands from the project root.

```bash
uv run --locked ruff check .
uv run --locked mypy
uv run --locked pytest
.venv/bin/python -m lowrider4 regression
.venv/bin/python -m lowrider4 release-check
```

Review the command output and any generated evidence. Use `reports/` for generated reports and `.local/` for private working evidence. Commit only the exact, rights-cleared and publication-safe evidence needed for a review. A release decision requires the applicable physical evidence, current configuration and owner acceptance.

### Branch and approval process

1. Check `git status --short --branch` and the current GitHub `main`. Use a feature branch from the appropriate base. Preserve any work owned by the operator.
2. Classify the change. Level 1 covers routine maintenance and documentation. Level 2 covers engineering or software behaviour. Level 3 covers safety-critical controller settings, machine qualification, approved baselines and manufacturing release.
3. Run the relevant checks and review the entire change. Open a pull request with the exact candidate revision, test scope and limitations. Check the actual GitHub settings and named CI result for the review head.
4. Resolve review conversations. The owner controls merge and explicitly accepts any Level 3 decision. Agent self-approval, automatic merging, force pushes and bypass are prohibited. If GitHub attributes a contribution to the owner, record any limit on independent GitHub approval and retain manual owner review.

## Backup and restore

Record active branches, worktrees, HEADs, unique commits, stashes and untracked inputs before repository repair or retirement. Preserve an approved baseline with its exact Git identity and its required source and evidence hashes. Take a backup before any operation that could remove unique work.

1. Save an independent Git bundle to a fresh directory on owner-controlled backup storage. From the project root, set `backup_dir` to that directory before running the commands below.

   ```bash
   git bundle create "$backup_dir/LowRider-4.bundle" --all
   git bundle verify "$backup_dir/LowRider-4.bundle"
   git rev-parse HEAD 'HEAD^{tree}' > "$backup_dir/git-identity.txt"
   git for-each-ref --format='%(refname) %(objectname)' > "$backup_dir/git-refs.txt"
   git status --short --branch > "$backup_dir/worktree-status.txt"
   ```

2. Back up private machine records, raw native files, unpublished worktree files, externally stored artefacts and retained reports separately. Include their relative paths and SHA-256 digests. Preserve controller credentials in the owner's protected storage. Keep private backups off the public remote.
3. Test recovery into an isolated directory. Clone the bundle with `git clone --mirror` to preserve the stored ref names, compare them with `git-refs.txt` and check the recorded commit and tree. Use a working clone of that mirror to recreate the locked environment and run the applicable offline checks. Verify separately restored files against their hashes. Retain the date and outcome of the restore test. [Git bundle documentation](https://git-scm.com/docs/git-bundle).
4. Keep the original checkout intact until the restored copy and the evidence required by the task have been inspected. A pushed branch and IDE local history each cover only part of the recovery set.
