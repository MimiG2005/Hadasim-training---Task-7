# Asset Catalog – Client

This project simulates a client that uploads assets from a watched directory
to a centralized server for persistent storage.

The client monitors a local directory for new files, calculates a unique hash
for each asset, uploads it to a remote server, and stores metadata and state
locally to prevent duplicate uploads.

---

## Features

- CLI-based client
- Watches a directory for new files
- Prevents duplicate uploads (even across restarts)
- Recovers state from previous executions
- Stores metadata and upload state locally
- Fully tested with automated tests (pytest)


